# Chengshuo Du

Static academic homepage served by GitHub Pages. Open `index.html` directly or run `python -m http.server 8000 --bind 127.0.0.1` in this folder.

Education is in `index.html`. To add a publication, enter its title, venue, authors, and proceedings URL or local PDF path in `publications.json`, then run `python render_publications.py`. Store local PDFs in `papers/`. Commit the updated HTML together with the data. The site requires no server-side code or JavaScript.
