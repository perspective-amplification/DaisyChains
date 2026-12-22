# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (c) 2026 Oliver Gardiner
"""Checks a chain library and builds the site that publishes it.

A library is library.json and chains/<key>.json, as
docs/design/library-format.md lays out. Every chain is checked with
DaisyFX's tools/chains/chainc.py, read from a DaisyFX checkout (by default
../DaisyFX, beside this repository). The site folder then gets index.json,
built from the chain files, a copy of each chain file, and index.html, the
page for people (tools/page.py, with page/ and vendor/), ready for GitHub
Pages.

    python tools/make_index.py                    # check, and build site/
    python tools/make_index.py --check            # check only
    python tools/make_index.py --daisyfx PATH --out PATH

chainc.py checks a chain's structure and references, and its credits and
versions. Whether each parameter it names exists on its effect is checked by
DaisyFX's host tests and by the pedal, not here.
"""

import argparse
import hashlib
import importlib.util
import json
import pathlib
import re
import shutil
import sys

import page

ROOT = pathlib.Path(__file__).resolve().parents[1]
INDEX_FORMAT = 1
MAX_INDEX_BYTES = 256 * 1024
MAX_CHAINS = 500
MAX_CHAIN_BYTES = 64 * 1024
NAME_LEN, DESCRIPTION_LEN = 60, 500
# A library's own rule: every chain says who wrote it, its licence and the
# oldest DaisyFX it needs (chainc.py allows them to be left out)
REQUIRED = ("author", "licence", "requires")


class LibraryError(Exception):
    pass


def load_chainc(daisyfx):
    """chainc.py from a DaisyFX checkout, as a module."""
    path = pathlib.Path(daisyfx) / "tools" / "chains" / "chainc.py"
    if not path.is_file():
        raise LibraryError(f"{path} not found: give a DaisyFX checkout with --daisyfx")
    spec = importlib.util.spec_from_file_location("chainc", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if not hasattr(module, "check_credits"):
        raise LibraryError(f"{path} is too old to check a chain's credits: update the DaisyFX checkout")
    return module


def text(value, cap, where, allow_empty=False):
    if not isinstance(value, str) or len(value) > cap or (not value and not allow_empty):
        raise LibraryError(f"{where}: text of {0 if allow_empty else 1}-{cap} characters")
    if any(ord(c) < 0x20 or 0x7F <= ord(c) < 0xA0 for c in value):
        raise LibraryError(f"{where}: has control characters")
    return value


def read_library(root):
    path = root / "library.json"
    try:
        library = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as e:
        raise LibraryError(f"library.json: {e}")
    if not isinstance(library, dict):
        raise LibraryError("library.json: a JSON object")
    extra = set(library) - {"name", "description", "source", "note"}
    if extra:
        raise LibraryError(f"library.json: unknown field(s) {', '.join(sorted(extra))}")
    source = library.get("source")
    if source is not None and not (isinstance(source, str) and re.fullmatch(r"https://[^\s\"<>]{1,200}", source)):
        raise LibraryError("library.json: source: an https address")
    return {
        "name": text(library.get("name"), NAME_LEN, "library.json: name"),
        "description": text(library.get("description", ""), DESCRIPTION_LEN, "library.json: description", allow_empty=True),
    }, source


def effects_of(node, found):
    if "effect" in node:
        found.add(node["effect"])
    for kind in ("series", "parallel", "split"):
        for child in node.get(kind, []):
            effects_of(child, found)
    return found


def build(root, chainc):
    """Returns (index, files, source): the index as a dict, each chain file's
    path in the library with its bytes, as they are to be published, and the
    library's source address from library.json, or None."""
    library, source = read_library(root)
    paths = sorted((root / "chains").glob("*.json"))
    if not paths:
        raise LibraryError("chains/: no chain files")
    if len(paths) > MAX_CHAINS:
        raise LibraryError(f"chains/: {len(paths)} chains, more than a library holds ({MAX_CHAINS})")
    entries, files = [], []
    for path in paths:
        data = path.read_bytes()
        if len(data) > MAX_CHAIN_BYTES:
            raise LibraryError(f"chains/{path.name}: {len(data)} bytes, more than a chain file may be ({MAX_CHAIN_BYTES})")
        try:
            chainc.convert(path)
        except chainc.ChainError as e:
            raise LibraryError(f"chains/{e}")
        chain = json.loads(data.decode("utf-8"))
        missing = [f for f in REQUIRED if f not in chain]
        if missing:
            raise LibraryError(f"chains/{path.name}: needs {', '.join(missing)}")
        entry = {"file": f"chains/{path.name}", "key": chain["key"], "name": chain["name"]}
        if isinstance(chain.get("note"), str):
            entry["note"] = chain["note"]
        entry.update({
            "author": chain["author"],
            "licence": chain["licence"],
            "effects": sorted(effects_of(chain["tree"], set())),
            "format": chain.get("format", 1),
            "requires": chain["requires"],
            "sha256": hashlib.sha256(data).hexdigest(),
        })
        entries.append(entry)
        files.append((entry["file"], data))
    index = {"format": INDEX_FORMAT, **library, "chains": entries}
    size = len(index_bytes(index))
    if size > MAX_INDEX_BYTES:
        raise LibraryError(f"index.json: {size} bytes, more than an index may be ({MAX_INDEX_BYTES})")
    return index, files, source


def index_bytes(index):
    return (json.dumps(index, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def write_site(out, index, files, source=None, root=ROOT):
    """Writes index.json, the chain files and the page into out, and removes
    chain files a previous build left there that the library no longer has."""
    chains = out / "chains"
    chains.mkdir(parents=True, exist_ok=True)
    keep = {pathlib.PurePosixPath(f).name for f, _ in files}
    for old in chains.glob("*.json"):
        if old.name not in keep:
            old.unlink()
    for name, data in files:
        (out / name).write_bytes(data)
    (out / "index.json").write_bytes(index_bytes(index))
    for folder in ("icons", "vendor"):
        if (out / folder).exists():
            shutil.rmtree(out / folder)
    shutil.copytree(root / "page" / "icons", out / "icons")
    shutil.copytree(root / "vendor", out / "vendor")
    shutil.copyfile(root / "page" / "style.css", out / "style.css")
    sizes = {f: len(data) for f, data in files}
    (out / "index.html").write_bytes(page.render(index, sizes, source).encode("utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--check", action="store_true", help="check only; write nothing")
    parser.add_argument("--daisyfx", type=pathlib.Path, default=ROOT.parent / "DaisyFX", help="a DaisyFX checkout")
    parser.add_argument("--out", type=pathlib.Path, default=ROOT / "site", help="the site folder to build")
    args = parser.parse_args()
    try:
        index, files, source = build(ROOT, load_chainc(args.daisyfx))
    except LibraryError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    keys = ", ".join(c["key"] for c in index["chains"])
    if args.check:
        print(f"{len(files)} chain(s) checked: {keys}")
        return 0
    write_site(args.out, index, files, source)
    print(f"{len(files)} chain(s) checked and written to {args.out}: {keys}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
