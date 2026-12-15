# Third-party components

Nothing is vendored in this repository.

| Component | Used for | Licence | Version |
| --- | --- | --- | --- |
| [DaisyFX](https://github.com/perspective-amplification/DaisyFX) `tools/chains/chainc.py` | Checking each chain (`tools/make_index.py` loads it from a DaisyFX checkout; not copied here) | GPL-3.0-or-later (same owner) | `main`; checks credits from d493b59 |
| Python 3 standard library | `tools/make_index.py` and its tests | PSF License | Python 3 as installed; CI uses the runner's `python3` |
| [actions/checkout](https://github.com/actions/checkout) | CI | MIT | v7 |
| [actions/upload-pages-artifact](https://github.com/actions/upload-pages-artifact) | Publishing to GitHub Pages | MIT | v5 |
| [actions/deploy-pages](https://github.com/actions/deploy-pages) | Publishing to GitHub Pages | MIT | v5 |

The actions are the versions DaisyFX's release workflow uses.
