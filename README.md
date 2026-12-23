# DaisyChains

Effect chains for [DaisyFX](https://github.com/perspective-amplification/DaisyFX) pedals, shared as files. This repository is Perspective Amplification's library: the base set of chains, and a layout anyone can copy to publish a library of their own.

A chain is a set of effects joined in series and parallel, with its own controls, written in DaisyFX's JSON form ([chain-json.md](https://github.com/perspective-amplification/DaisyFX/blob/main/docs/design/chain-json.md)). Each file here is one chain.

| | |
| --- | --- |
| Chains | Fly, Mysterious, Parallel Delay, Sandman, Streets, Exciter, Wet/Dry/Wet, Waterfall, How Soon, Ducked Ambience, Slide Harmony and Synth Lead, in [chains/](chains): DaisyFX's standard chains, changed here and copied into its built-in configuration. Exciter and Wet/Dry/Wet need DaisyFX v1.5.0, and are built in from its next release after v1.6.0; Slide Harmony needs v1.10.1, and it and Synth Lead are built in from the next release after that |
| Needs | DaisyFX v1.0.0 or later, or what a chain's `requires` says; DaisyControl from its next release after v1.3.0, which reads a chain's credits (v1.3.0 refuses these files) |
| Published at | https://perspective-amplification.github.io/DaisyChains/ (GitHub Pages, from `main`): a page listing the chains, `index.json` for apps, and the chain files |
| Licence | Chains CC BY 4.0; the tools GPL-3.0-or-later (see [Licence](#licence)) |
| Standard | [software-repo-standard](https://github.com/perspective-amplification/standards/blob/main/software-repo-standard.md) |

## Using a chain

Download a chain file and add it to a configuration in DaisyControl's configuration editor with **Add chain from file**, then upload the configuration. A chain browser in DaisyControl, with this library built in and other libraries added by their address, is planned (DaisyControl's [roadmap](https://github.com/perspective-amplification/DaisyControl/blob/main/roadmap.md), "Proposal: chain libraries").

## Making your own library

Copy this repository's layout:

```
library.json          your library's name, description and source address
chains/<key>.json     your chains, each with author, licence and requires
tools/                the check, index and page scripts, unchanged
page/, vendor/        the page's style sheet, marks, style tokens and fonts, unchanged
.github/workflows/    the check and Pages workflow, unchanged
```

Save a chain from DaisyControl's editor with **Save as JSON**, add `author`, `licence` and `requires` (see [CONTRIBUTING.md](CONTRIBUTING.md)), and push. The workflow checks every chain and publishes the library to your repository's GitHub Pages site (set its Pages source to GitHub Actions). The format is in [docs/design/library-format.md](docs/design/library-format.md).

## Checking and building

The check needs a DaisyFX checkout beside this repository (`../DaisyFX`), for its `tools/chains/chainc.py`, and Python 3.

```sh
python tools/make_index.py --check          # check every chain
python tools/make_index.py                  # check, and build site/ (the page, index.json and the chain files)
python -m unittest discover -s test         # the script's tests
```

`--daisyfx PATH` names another DaisyFX checkout. The check covers each chain's structure, references, credits and versions. Whether every parameter a chain names exists on its effect is checked by DaisyFX's host tests and by the pedal, not here.

## Companion projects

| Project | Contents | Tested with this repository |
|---------|----------|-----------------------------|
| [DaisyFX](https://github.com/perspective-amplification/DaisyFX) | Pedal firmware; the chain JSON form and `chainc.py` | `main` from d493b59 (after v1.1.0), which checks a chain's credits. The base set runs on v1.0.0 and v1.1.0; Wet/Dry/Wet and Exciter on v1.5.0. |
| [DaisyControl](https://github.com/perspective-amplification/DaisyControl) | The control app, which adds chains to configurations | v1.13.0, which has a copy of this library built in |

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Contributions are under the licences below.

## Licence

Copyright (c) 2026 Oliver Gardiner and the authors named in each chain.

- **Chains** (`chains/`, `library.json`) are licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) (CC BY 4.0): share and adapt them, giving credit to the author each chain names. See [chains/LICENSE.md](chains/LICENSE.md). This is an exception to the standard's GPL-3.0-or-later, for a reason: chains are small data files that go into configurations people build and share, and their authors should keep the credit. CC BY 4.0 is compatible with GPLv3, so DaisyFX can carry chains in its built-in configuration with the credits in its notice.
- **Tools, tests, workflows and the page** are GPL-3.0-or-later: see [LICENSE](LICENSE).
- **Fonts** (Inter, JetBrains Mono) are under the SIL Open Font License 1.1, with their licences beside them in `vendor/fonts/`.

Third-party components: see [docs/third-party.md](docs/third-party.md).

Source location: https://github.com/perspective-amplification/DaisyChains
