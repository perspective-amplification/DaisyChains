# Roadmap

Planned work for DaisyChains. What exists now is described in the [README](README.md) and [docs/design/library-format.md](docs/design/library-format.md). The plan for chain libraries as a whole is in DaisyControl's roadmap ("Proposal: chain libraries (DaisyChains)"), with the decisions made on 2026-12-15: chains CC BY 4.0 with `author` and `licence`; each chain stating `format` and `requires`; the index generated, never written by hand; the app fetching library data only when the user acts.

## Done

- [x] The library set up (2026-12-15): the base set (Fly, Mysterious, Parallel Delay, Sandman, Streets) copied from DaisyFX's `chains/` at d493b59 with `author` "Perspective Amplification", `licence` CC-BY-4.0, `format` 1 and `requires` 1.0.0, otherwise unchanged; `tools/make_index.py` and its tests; the check and Pages workflow. `requires` is 1.0.0 because the chain files are unchanged since DaisyFX v1.0.0, whose built-in configuration had all five. Checked locally: `make_index.py --check` passes, its tests pass, and DaisyControl `main` (ce96774) compiles each chain file. Not yet checked: the workflow on GitHub and the Pages site, which needs the repository's Pages source set to GitHub Actions.

## Next

- [ ] DaisyFX takes its standard chains from here (DaisyControl's order, step 3): `chainc.py` checks the copies in `configs/default.json` against a DaisyChains checkout, and DaisyFX's release notice credits the chains' authors. Open: whether DaisyFX keeps its own copy of the chain files.
- [ ] Parameter checks. The check here cannot tell whether a parameter a chain names exists on its effect: DaisyFX's host tests and the pedal can. If each DaisyFX release published its effects and their parameters, the workflow could check every chain against them, and check `requires` too, rather than trusting the author's. Needs a change in DaisyFX first.
- [ ] A landing page for the Pages site, listing the chains for people, in the web app style. Not needed by the app, which reads `index.json`.
- [ ] The full CC BY 4.0 licence text in the repository, beside the link in `chains/LICENSE.md`, if the owner wants it (it is not yet fetched).
