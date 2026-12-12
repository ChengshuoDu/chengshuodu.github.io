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
        mark = "*" if name in paper["equal"] else ""
        if name in paper["corresponding"]:
            mark += "†"
        authors.append(label + (f"<sup>{mark}</sup>" if mark else ""))
    p = {k: escape(v, quote=True) for k, v in paper.items() if isinstance(v, str)}
    entries.append(f'''        <article class="paper" aria-labelledby="{p['id']}-title">
          <div class="plate"><img src="assets/img/{p['id']}-framework.webp" alt="{p['alt']}"></div>
          <div class="paper-copy">
            <p class="meta">{p['venue']}</p>
            <h3 id="{p['id']}-title">{p['title']}</h3>
            <p class="authors">{", ".join(authors)}</p>
            <p class="abstract">{p['summary']}</p>
            <div class="links">
              <a href="assets/papers/{p['id']}.pdf" aria-label="{p['id'].upper()} {p['pdfLabel']} (PDF)">{p['pdfLabel']} <span>PDF</span></a>
              <a href="{p['code']}" aria-label="{p['id'].upper()} code on GitHub">Code ↗</a>
            </div>
          </div>
        </article>''')

page = root / "index.html"
head, tail = page.read_text(encoding="utf-8").split("<!-- papers:start -->")
_, tail = tail.split("<!-- papers:end -->")
page.write_text(head + "<!-- papers:start -->\n" + "\n".join(entries)
                + "\n        <!-- papers:end -->" + tail, encoding="utf-8")
