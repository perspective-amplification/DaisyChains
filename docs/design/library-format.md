# Chain library format

This is the contract between a chain library, such as this repository, and an app that reads it, such as [DaisyControl](https://github.com/perspective-amplification/DaisyControl). It covers the library's files and the `index.json` built from them. The chain files themselves are in DaisyFX's JSON form, specified in DaisyFX [docs/design/chain-json.md](https://github.com/perspective-amplification/DaisyFX/blob/main/docs/design/chain-json.md); this document does not repeat it.

Index format **1**, from 2026-12-15.

## In the repository

```
library.json         the library's name and description
chains/<key>.json    one chain to a file, named for its key
```

`library.json`:

| Field | Required | Type |
| --- | --- | --- |
| `name` | yes | text, 1-60 characters |
| `description` | no | text, 0-500 characters |
| `source` | no | the library's repository, an `https` address; shown on the page, not in the index |
| `note` | no | free text for readers, not published |

Text here and in the index is Unicode without control characters. Any other field is an error.

Each chain file must pass DaisyFX's `tools/chains/chainc.py` (structure, references, credits and versions) and, as this library's own rule, carry `author`, `licence` and `requires`. A chain file is at most 64 KB (65536 bytes), and a library has at most 500 chains.

`tools/make_index.py` checks all of this and builds the site. Nobody writes `index.json` by hand.

## Published

The site has `index.json` at its root and each chain file at the path the index gives, byte for byte as in the repository. Beside them is `index.html`, a page for people listing the chains with download links and a link to `index.json`, built from the same index (`tools/page.py`), with its style sheet, fonts and marks (`style.css`, `vendor/`, `icons/`). An app reads `index.json`, never the page. Files are UTF-8 JSON with LF line endings (`.gitattributes`), so the bytes, and their hashes, are the same whatever system checked them out.

A library's address is the address of its `index.json`, or of the folder that holds it (the app adds `index.json`). For this library, the folder is the repository's GitHub Pages site.

To be read by DaisyControl (from v1.5.0), a library is published as a site, as GitHub Pages publishes this one:

- over `https` (DaisyControl also accepts `http` on `localhost` and `127.0.0.1`, to try a library before publishing it);
- with its index and chain files served as `application/json`, so raw file links, served as `text/plain`, are refused;
- with a header that lets other sites read the files, such as `Access-Control-Allow-Origin: *`, which GitHub Pages sends;
- without a redirect to another site.

DaisyControl sends no cookies or credentials with these requests.

## index.json

```json
{
  "format": 1,
  "name": "Perspective Amplification chains",
  "description": "The base set of chains for DaisyFX, from Perspective Amplification.",
  "chains": [
    {
      "file": "chains/fly.json",
      "key": "fly",
      "name": "Fly",
      "note": "Autowah V2 into a tempo-synced 3/16 delay. …",
      "author": "Perspective Amplification",
      "licence": "CC-BY-4.0",
      "effects": ["autowah_v2", "delay"],
      "format": 1,
      "requires": "1.0.0",
      "sha256": "236e0035…"
    }
  ]
}
```

| Field | Meaning |
| --- | --- |
| `format` | The index format, 1. A reader refuses a newer format and says to update the reader. |
| `name`, `description` | From `library.json`. `description` may be empty. |
| `chains` | One entry per chain file, in file name order, at most 500. |

Each entry:

| Field | Meaning |
| --- | --- |
| `file` | The chain file's path, relative to `index.json`: `chains/<key>.json`. |
| `key`, `name` | The chain's, from its file. |
| `note` | The chain's `note`, if it has one. |
| `author`, `licence` | The chain's credits. `licence` is an SPDX identifier. |
| `effects` | The effect type keys the chain uses, sorted, each once. |
| `format` | The chain file format (1 if the file does not say). |
| `requires` | The oldest DaisyFX release with every effect and parameter the chain uses, such as `1.0.0`. A hint for showing and filtering: whether a chain fits a pedal is decided by the pedal's own effect list. |
| `sha256` | The SHA-256 of the chain file's bytes, as 64 lower-case hexadecimal digits. |

The index is at most 256 KB (262144 bytes).

## For a reader

What a library serves is untrusted data, like a file the user opens or what a pedal sends:

- Refuse an index or a chain file over its size limit, an index with more than 500 chains, and an index `format` newer than the reader knows.
- Fetch a chain file only from the address `file` gives, resolved against the index's address, and only if it stays on the same site; refuse anything else.
- Use a chain file only if its SHA-256 matches its entry's `sha256`.
- Check the chain fully, as from any file, before adding it, and show text only as text, never as HTML.

These limits are chosen, not measured: the five chains of the base set were about 18 KB together.

## Changes

A change to this format is made here first, with a new index `format` if an older reader would misread the new index, and then in the readers. Adding an entry field that a reader can ignore does not need a new format.
