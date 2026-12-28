"""Makes the search ignore Greek accents, so "εγκατασταση" finds "εγκατάσταση"."""

from pathlib import Path

from mkdocs.exceptions import PluginError

MARKER = "/* greek-search */"

# Runs before the Material search worker handles a message.
# Type 0 sets up the index and type 2 is a search query.
PATCH = MARKER + r"""
addEventListener("message", ({ data: message }) => {
  const fold = text => (text || "").toLowerCase().normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "").replace(/ς/g, "σ")
  if (message.type === 0) {
    lunr.Token = class extends lunr.Token {
      constructor(text, metadata) { super(fold(text), metadata) }
    }
  } else if (message.type === 2) {
    message.data = fold(message.data)
  }
})
"""


def on_post_build(config, **kwargs):
    workers = Path(config["site_dir"], "assets", "javascripts", "workers")
    files = list(workers.glob("search.*.min.js"))
    if not files:
        raise PluginError(f"greek_search: no search worker found in {workers}")
    for file in files:
        code = file.read_text(encoding="utf-8")
        if not code.startswith(MARKER):
            file.write_text(PATCH + code, encoding="utf-8")
