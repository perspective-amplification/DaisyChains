# Agent guide

DaisyChains is a library of effect chains for DaisyFX pedals: chain files, the script that checks them and builds `index.json`, and the workflow that publishes them on GitHub Pages. It follows the [Perspective Amplification software standard](https://github.com/perspective-amplification/standards/blob/main/software-repo-standard.md) and the [project families](https://github.com/perspective-amplification/standards/blob/main/project-families.md) conventions. The firmware is [DaisyFX](https://github.com/perspective-amplification/DaisyFX); the app that reads this library is [DaisyControl](https://github.com/perspective-amplification/DaisyControl). The rules below are the essential ones and apply even if those documents cannot be read.

## Where things are

- `chains/<key>.json`: one chain to a file, in DaisyFX's JSON form, specified in DaisyFX [docs/design/chain-json.md](https://github.com/perspective-amplification/DaisyFX/blob/main/docs/design/chain-json.md). That document is the contract for chain files; do not copy it here.
- `library.json`, `index.json` and what an app may expect of them: [docs/design/library-format.md](docs/design/library-format.md), the contract DaisyControl reads.
- `tools/make_index.py` checks the chains with DaisyFX's `tools/chains/chainc.py` and builds `site/`. It expects a DaisyFX checkout at `../DaisyFX` (a sibling of this repository), or one named with `--daisyfx`; its working copy may be ahead of the published branch, so say which you used. CI uses DaisyFX's `main`.
- Planned work: [roadmap.md](roadmap.md).

## Rules

- Chains are data. Do not invent a chain, an effect key, a parameter ID or a range: take chains from their authors (a file saved by DaisyControl, or the owner's), and check effect keys and parameters against DaisyFX's effects or a pedal. Say what was not checked: the check here does not know whether a parameter exists, nor what a chain costs on the processor.
- Never write `index.json` by hand or commit it: `make_index.py` builds it. `site/` is build output.
- Every chain carries `author`, `licence` and `requires`. Do not change a chain's `author` or `licence` without its author's agreement; changing a chain otherwise keeps the credit and is noted in its `note` or the commit.
- This library is the only source of DaisyFX's standard chains (Fly, Mysterious, Parallel Delay, Sandman, Streets). DaisyFX's `configs/default.json` carries copies, which its `chainc.py` checks against this repository: a change to one of these chains here must be copied there, with its credits, and reaches pedals only with a DaisyFX release. Do not remove or rename one without the owner.
- `requires` is the oldest DaisyFX release with every effect and parameter the chain uses. Raise it when a chain starts using something newer; do not guess it lower than you can show.
- Changes to the chain JSON form are made in DaisyFX's `chain-json.md` and `chainc.py` first. Changes to the library format are made in `docs/design/library-format.md` first, with a new index `format` when an older reader would misread the index, and then in DaisyControl. Keep the two in step and say which versions work together in the README's companion table.
- Do not connect to, flash or otherwise operate hardware unless asked. Report only checks actually performed, and distinguish the script's checks, DaisyFX's host tests and checks on a pedal.
- Licences: chains and `library.json` are CC BY 4.0 (`chains/LICENSE.md`); tools, tests and workflows are GPL-3.0-or-later (`LICENSE`, unmodified). The exception for chains is stated in the README: they are data shared between users, and their authors keep the credit. New tool, test and workflow files start with `SPDX-License-Identifier: GPL-3.0-or-later` and `Copyright (c) <year> Oliver Gardiner` (as `#` comments in Python and YAML). Preserve copyright notices.
- Record every dependency in [docs/third-party.md](docs/third-party.md). The script uses only Python's standard library and DaisyFX's `chainc.py`; keep it that way unless the owner decides otherwise.
- The site's page (`tools/page.py`, `page/style.css`) follows the [web app style standard](https://github.com/perspective-amplification/standards/blob/main/webapp-style/webapp-style-standard.md): use the variables and components of `vendor/pa-style/pa-tokens.css` (a copy of the standard's, recorded in `docs/third-party.md`) rather than inventing styles, with no colours or fonts of the page's own in `style.css`. If something is missing, add it to the standard's tokens first, then copy the file here again. Fonts are self-hosted from `vendor/fonts/`: the page makes no requests to other sites for code, fonts or images. Text from a library is escaped into the page, never inserted as markup. Do not edit `vendor/` for routine work.
- Do not commit generated output, binaries, IDE settings or machine-specific paths. The fonts in `vendor/fonts/` are the exception, being redistributable and recorded.
- Keep design documents aligned with changes. Planned work belongs in `roadmap.md`; do not describe it as implemented.
- Write in British English.
- Commit or push only when asked.

## Build and verification

There is no build step beyond the index. Run from the repository root, with DaisyFX at `../DaisyFX`:

```sh
python tools/make_index.py --check        # check every chain
python tools/make_index.py                # check, and build site/
python -m unittest discover -s test       # the script's tests
```

Report the commands you ran and what they showed.
