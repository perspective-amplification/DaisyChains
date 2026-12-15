# Third-party components

The page's fonts and style tokens are vendored, as the web app style standard asks: the page loads nothing from other sites.

| Component | Used for | Licence | Version |
| --- | --- | --- | --- |
| [DaisyFX](https://github.com/perspective-amplification/DaisyFX) `tools/chains/chainc.py` | Checking each chain (`tools/make_index.py` loads it from a DaisyFX checkout; not copied here) | GPL-3.0-or-later (same owner) | `main`; checks credits from d493b59 |
| Python 3 standard library | `tools/make_index.py` and its tests | PSF License | Python 3 as installed; CI uses the runner's `python3` |
| [actions/checkout](https://github.com/actions/checkout) | CI | MIT | v7 |
| [actions/upload-pages-artifact](https://github.com/actions/upload-pages-artifact) | Publishing to GitHub Pages | MIT | v5 |
| [actions/deploy-pages](https://github.com/actions/deploy-pages) | Publishing to GitHub Pages | MIT | v5 |

| [Inter](https://github.com/rsms/inter) (`vendor/fonts/inter/`: Regular, SemiBold and Bold `.woff2`) | The page's text | SIL Open Font License 1.1 (`vendor/fonts/inter/LICENSE.txt`) | Release v4.1, files from `Inter-4.1.zip` `web/` unchanged, copied from DaisyControl's `vendor/fonts/inter/` |
| [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono) (`vendor/fonts/jetbrains-mono/`: Regular and Bold `.woff2`) | Keys, effects, sizes and hashes on the page | SIL Open Font License 1.1 (`vendor/fonts/jetbrains-mono/OFL.txt`) | Release v2.304, files from `JetBrainsMono-2.304.zip` `fonts/webfonts/` unchanged, copied from DaisyControl's `vendor/fonts/jetbrains-mono/` |

The actions are the versions DaisyFX's release workflow uses.

## Perspective Amplification's own files

Not third-party, but copied from other repositories, so their source is recorded here to keep drift visible.

| File | From | Version |
| --- | --- | --- |
| `vendor/pa-style/pa-tokens.css` | [standards](https://github.com/perspective-amplification/standards) `webapp-style/pa-tokens.css`, unchanged | Commit `b2493c3aa6a85ae1fbe7ab03aeb62f4c8ad4174e` |
| `page/icons/mark-on-dark.svg`, `favicon.svg`, `favicon.ico` | The website repository's `assets/logo/`, unchanged, copied from DaisyControl's `icons/` | Commit `b43fa6074138408fdaa4256ab8112a72ffea6d75` |

The website repository states no licence for the brand marks; they are the project's own and are used as the style standard directs (not recoloured or stretched).
