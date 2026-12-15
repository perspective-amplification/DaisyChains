# Contributing a chain

Chains are welcome, from anyone. Open a pull request that adds one file to `chains/`.

1. Build and try the chain on a pedal with DaisyControl, then save it with **Save as JSON** in the configuration editor.
2. Name the file for the chain's key: `chains/<key>.json`. The key must not be one this library already has.
3. Add these fields after `name`:

   ```json
   "author": "Your name",
   "licence": "CC-BY-4.0",
   "format": 1,
   "requires": "1.1.0",
   ```

   - `author`: the name you want credited, 1-100 characters.
   - `licence`: `CC-BY-4.0`. Chains in this library are under CC BY 4.0; by opening the pull request you agree to share yours under it.
   - `requires`: the oldest DaisyFX release with every effect and parameter the chain uses. If unsure, give the release your pedal runs.
   - A `note` saying what the chain is for and how to play it helps others.
4. Run the check (see the README) if you can; the pull request runs it anyway.

The check covers the chain's structure, references and credits. It cannot tell whether a parameter exists on its effect, nor how much of the pedal's processor the chain takes: say in the pull request which pedal and firmware you tried it on.

Changes to the tools follow the [software repository standard](https://github.com/perspective-amplification/standards/blob/main/software-repo-standard.md) and are GPL-3.0-or-later.
