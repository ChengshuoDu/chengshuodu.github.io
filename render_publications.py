"""Regenerate the static publication entries after editing publications.json."""
import json
from html import escape
from pathlib import Path

root = Path(__file__).resolve().parent
papers = json.loads((root / "publications.json").read_text(encoding="utf-8"))
entries = []
for paper in papers:
    authors = []
    for name in paper["authors"]:
        label = escape(name)
        if name == "Chengshuo Du":
            label = f"<strong>{label}</strong>"
        mark = "*" if name in paper.get("equal", []) else ""
        if name in paper.get("corresponding", []):
            mark += "†"
        authors.append(label + (f"<sup>{mark}</sup>" if mark else ""))
    p = {k: escape(v, quote=True) for k, v in paper.items() if isinstance(v, str)}
    if "proceedings" in p:
        entries.append(f'''        <article class="paper citation" aria-labelledby="{p['id']}-title">
          <p class="meta">{p['venue']}</p>
          <div>
            <h3 id="{p['id']}-title"><a href="{p['proceedings']}">{p['title']}</a></h3>
            <p class="authors">{", ".join(authors)}</p>
          </div>
        </article>''')
        continue
    entries.append(f'''        <article class="paper" aria-labelledby="{p['id']}-title">
          <div class="plate"><img src="assets/img/{p['id']}-framework.webp" alt="{p['alt']}"></div>
          <div class="paper-copy">
            <p class="meta">{p['venue']}</p>
            <h3 id="{p['id']}-title">{p['title']}</h3>
            <p class="authors">{", ".join(authors)}</p>
            <p class="abstract">{p['summary']}</p>
            <div class="links">
              <a href="{p['pdf']}" aria-label="{p['id'].upper()} author version (PDF)">Paper (PDF)</a>
              <a href="{p['code']}" aria-label="{p['id'].upper()} code on GitHub">Code ↗</a>
            </div>
          </div>
        </article>''')

page = root / "index.html"
head, tail = page.read_text(encoding="utf-8").split("<!-- papers:start -->")
_, tail = tail.split("<!-- papers:end -->")
page.write_text(head + "<!-- papers:start -->\n" + "\n".join(entries)
                + "\n        <!-- papers:end -->" + tail, encoding="utf-8")
