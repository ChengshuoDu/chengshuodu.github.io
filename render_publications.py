"""Regenerate the static publication entries after editing publications.json."""
import json
from html import escape
from pathlib import Path
from shutil import copyfile

root = Path(__file__).resolve().parent
papers = json.loads((root / "publications.json").read_text(encoding="utf-8"))
sections = {"papers": [], "working-papers": []}
for paper in papers:
    if "pdf_source" in paper:
        copyfile(root / paper["pdf_source"], root / paper["pdf"])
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
    resource_links = []
    for key, label in (("pdf", "PDF"), ("code", "Code"), ("talk", "Talk"), ("poster", "Poster")):
        if p.get(key):
            resource_links.append(f'<a href="{p[key]}" aria-label="{label} for {p["title"]}">{label}</a>')
    links = ""
    if resource_links:
        links = f'\n            <div class="paper-links">{" ".join(resource_links)}</div>'
    byline = ", ".join(authors)
    if paper.get("alphabetical"):
        byline += ' <em>(alphabetical order)</em>'
    author_line = f'\n            <p class="authors">{byline}</p>' if byline else ""
    if "target" in p:
        section = "working-papers"
        venue = f'{p["target"]} · {p["status"]}' if p.get("status") else f'Target · {p["target"]}'
    else:
        section = "papers"
        venue = p["venue"]
    if "proceedings" in p:
        venue = f'<a href="{p["proceedings"]}">{venue}</a>'
    if p.get("presentation"):
        venue += f' <strong class="presentation">{p["presentation"]}</strong>'
    sections[section].append(f'''        <article class="paper" aria-labelledby="{p['id']}-title">
          <p class="meta">{venue}</p>
          <div>
            <h3 id="{p['id']}-title">{p['title']}</h3>{author_line}{links}
          </div>
        </article>''')

page = root / "index.html"
html = page.read_text(encoding="utf-8")
for section, entries in sections.items():
    start = f"<!-- {section}:start -->"
    end = f"<!-- {section}:end -->"
    head, rest = html.split(start)
    _, tail = rest.split(end)
    html = head + start + "\n" + "\n".join(entries) + "\n        " + end + tail
page.write_text(html, encoding="utf-8")
