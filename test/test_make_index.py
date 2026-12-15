# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (c) 2026 Oliver Gardiner
"""Tests for tools/make_index.py. They need a DaisyFX checkout, as the
script does: ../DaisyFX beside this repository, or the folder named by the
DAISYFX environment variable.

    python -m unittest discover -s test
"""

import hashlib
import json
import os
import pathlib
import shutil
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import make_index  # noqa: E402

DAISYFX = pathlib.Path(os.environ.get("DAISYFX", ROOT.parent / "DaisyFX"))
CHAINC = make_index.load_chainc(DAISYFX)


class Library:
    """A copy of this repository's library in a temporary folder, to change."""

    def __init__(self):
        self.dir = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.dir.name)
        shutil.copy(ROOT / "library.json", self.root / "library.json")
        shutil.copytree(ROOT / "chains", self.root / "chains")

    def chain(self, key):
        return json.loads((self.root / "chains" / f"{key}.json").read_text(encoding="utf-8"))

    def write(self, key, chain):
        (self.root / "chains" / f"{key}.json").write_text(json.dumps(chain), encoding="utf-8")

    def build(self):
        return make_index.build(self.root, CHAINC)


class MakeIndexTests(unittest.TestCase):
    def setUp(self):
        self.lib = Library()
        self.addCleanup(self.lib.dir.cleanup)

    def refused(self, pattern):
        with self.assertRaisesRegex(make_index.LibraryError, pattern):
            self.lib.build()

    def test_the_library_builds_an_index_of_every_chain(self):
        index, files = self.lib.build()
        self.assertEqual(index["format"], 1)
        self.assertEqual(index["name"], "Perspective Amplification chains")
        keys = [c["key"] for c in index["chains"]]
        self.assertEqual(keys, ["fly", "mysterious", "parallel_delay", "sandman", "streets"])
        fly = index["chains"][0]
        self.assertEqual(list(fly), ["file", "key", "name", "note", "author", "licence", "effects", "format", "requires", "sha256"])
        self.assertEqual(fly["effects"], ["autowah_v2", "delay"])
        data = dict(files)["chains/fly.json"]
        self.assertEqual(fly["sha256"], hashlib.sha256(data).hexdigest())
        self.assertEqual(data, (self.lib.root / "chains" / "fly.json").read_bytes(), "published as it is")

    def test_the_site_has_the_index_and_the_chains_and_loses_old_ones(self):
        out = self.lib.root / "site"
        (out / "chains").mkdir(parents=True)
        (out / "chains" / "gone.json").write_text("{}", encoding="utf-8")
        index, files = self.lib.build()
        make_index.write_site(out, index, files)
        self.assertEqual(json.loads((out / "index.json").read_text(encoding="utf-8")), index)
        self.assertEqual(sorted(p.name for p in (out / "chains").iterdir()),
                         ["fly.json", "mysterious.json", "parallel_delay.json", "sandman.json", "streets.json"])

    def test_chainc_refusals_are_reported_with_the_file(self):
        fly = self.lib.chain("fly")
        fly["tree"] = {"effect": "delay"}
        self.lib.write("fly", fly)
        self.refused(r"chains/fly\.json: ")

    def test_a_file_must_be_named_for_its_key(self):
        (self.lib.root / "chains" / "fly.json").rename(self.lib.root / "chains" / "flies.json")
        self.refused(r"named for its key")

    def test_every_chain_needs_its_credits(self):
        for field in make_index.REQUIRED:
            with self.subTest(field=field):
                lib = Library()
                self.addCleanup(lib.dir.cleanup)
                fly = lib.chain("fly")
                del fly[field]
                lib.write("fly", fly)
                with self.assertRaisesRegex(make_index.LibraryError, rf"chains/fly\.json: needs {field}"):
                    lib.build()

    def test_bad_credits_are_refused_by_chainc(self):
        fly = self.lib.chain("fly")
        fly["requires"] = "v1.0.0"
        self.lib.write("fly", fly)
        self.refused(r"requires: a DaisyFX version")

    def test_limits(self):
        fly = self.lib.chain("fly")
        fly["note"] = "x" * make_index.MAX_CHAIN_BYTES
        self.lib.write("fly", fly)
        self.refused(r"more than a chain file may be")

    def test_an_index_over_its_limit_is_refused(self):
        old = make_index.MAX_INDEX_BYTES
        make_index.MAX_INDEX_BYTES = 1000
        self.addCleanup(setattr, make_index, "MAX_INDEX_BYTES", old)
        self.refused(r"index\.json: \d+ bytes, more than an index may be")

    def test_library_json_is_checked(self):
        cases = [
            ({"description": "no name"}, r"name: text of 1-60"),
            ({"name": "A", "colour": "red"}, r"unknown field\(s\) colour"),
            ({"name": "A\u0007"}, r"control characters"),
            ({"name": "A", "description": "x" * 501}, r"description: text of 0-500"),
        ]
        for library, pattern in cases:
            with self.subTest(pattern=pattern):
                (self.lib.root / "library.json").write_text(json.dumps(library), encoding="utf-8")
                self.refused(pattern)

    def test_a_library_with_no_chains_is_refused(self):
        shutil.rmtree(self.lib.root / "chains")
        (self.lib.root / "chains").mkdir()
        self.refused(r"no chain files")


if __name__ == "__main__":
    unittest.main()
