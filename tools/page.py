# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (c) 2026 Oliver Gardiner
"""The library's page: index.html for the site, built from the index by
tools/make_index.py, so it needs no script to show the chains.

Every piece of text from the library is escaped: chain files are data,
possibly from other people, and never become markup.
"""

from html import escape

# What the page shows of a chain's licence: a link to the SPDX entry
SPDX_URL = "https://spdx.org/licenses/{}.html"
DAISYCONTROL_URL = "https://perspective-amplification.github.io/DaisyControl/"
CHAIN_JSON_URL = "https://github.com/perspective-amplification/DaisyFX/blob/main/docs/design/chain-json.md"


def e(text):
    return escape(str(text), quote=True)


def kilobytes(size):
    return f"{size / 1024:.1f} KB"


def chain_card(chain, size):
    note = f'<p class="note">{e(chain["note"])}</p>' if chain.get("note") else '<p class="note"></p>'
    effects = ", ".join(f"<code>{e(k)}</code>" for k in chain["effects"])
    licence = chain["licence"]
    return f"""
      <article class="pa-card chain" aria-labelledby="chain-{e(chain['key'])}">
        <h3 id="chain-{e(chain['key'])}">{e(chain['name'])}</h3>
        {note}
        <dl class="facts">
          <dt>Key</dt><dd><code>{e(chain['key'])}</code></dd>
          <dt>Author</dt><dd>{e(chain['author'])}</dd>
          <dt>Licence</dt><dd><a href="{e(SPDX_URL.format(licence))}">{e(licence)}</a></dd>
          <dt>Effects</dt><dd>{effects}</dd>
          <dt>Needs</dt><dd>DaisyFX <span class="pa-value">v{e(chain['requires'])}</span> or later</dd>
        </dl>
        <div class="actions">
          <a class="pa-btn" href="{e(chain['file'])}" download>Download {e(chain['name'])}</a>
          <span class="pa-value">{kilobytes(size)}</span>
        </div>
        <p class="hash">SHA-256 <code>{e(chain['sha256'])}</code></p>
      </article>"""


def render(index, sizes, source=None):
    """index.html for the site. sizes maps each chain's file to its size in
    bytes; source is the library's repository address, if library.json gives
    one."""
    count = len(index["chains"])
    cards = "".join(chain_card(c, sizes[c["file"]]) for c in index["chains"])
    description = f'<p class="lead">{e(index["description"])}</p>' if index.get("description") else ""
    source_link = f' Source: <a href="{e(source)}">{e(source)}</a>.' if source else ""
    return f"""<!DOCTYPE html>
<!-- Built by tools/make_index.py from the library's chain files: do not edit. -->
<html lang="en" data-theme="auto">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(index['name'])}</title>
<link rel="icon" href="icons/favicon.svg" type="image/svg+xml">
<link rel="icon" href="icons/favicon.ico" sizes="any">
<link rel="stylesheet" href="vendor/pa-style/pa-tokens.css">
<link rel="stylesheet" href="style.css">
<link rel="alternate" type="application/json" href="index.json" title="The library's index">
<script>
  // The style tokens' dark buttons follow data-theme="dark", not "auto":
  // follow the system's setting with the explicit themes instead.
  const dark = matchMedia("(prefers-color-scheme: dark)");
  const follow = () => {{ document.documentElement.dataset.theme = dark.matches ? "dark" : "light"; }};
  follow();
  dark.addEventListener("change", follow);
</script>
</head>
<body>
<div class="page">
  <header class="pa-appbar">
    <a class="home" href="./"><img src="icons/mark-on-dark.svg" alt="Perspective Amplification"><span class="pa-appname">DaisyChains</span></a>
  </header>
  <main>
    <div class="pa-stack">
      <section class="pa-card" aria-labelledby="title">
        <p class="pa-overline">Chain library</p>
        <h1 id="title">{e(index['name'])}</h1>
        {description}
        <p>Effect chains for DaisyFX pedals, one file each. To use one, download it, open the configuration editor in <a href="{DAISYCONTROL_URL}">DaisyControl</a>, choose <b>Add chain from file</b>, then upload the configuration to the pedal. A chain's file has credits that DaisyControl v1.3.0 and older cannot read.</p>
        <p>For apps: the library's <a href="index.json" type="application/json">index.json</a> lists every chain with its SHA-256. The files are in DaisyFX's <a href="{CHAIN_JSON_URL}">chain JSON form</a>.</p>
      </section>
      <section aria-labelledby="chains-title">
        <h2 id="chains-title">Chains <span class="pa-value lead">{count}</span></h2>
        <div class="chains">{cards}
        </div>
      </section>
    </div>
  </main>
  <footer class="pa-footer">
    <p>Chains are shared under the licence each one names, with credit to its author. This page and the tools that build it are GPL-3.0-or-later.{source_link}</p>
    <p>Perspective Amplification</p>
  </footer>
</div>
</body>
</html>
"""
