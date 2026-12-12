# Chengshuo Du

Static academic homepage served by GitHub Pages. Open `index.html` directly or run `python -m http.server 8000 --bind 127.0.0.1` in this folder.

Education is in `index.html`. For publication changes, edit `publications.json`, place the corresponding PDF and figure in `assets/papers/` and `assets/img/`, and run `python render_publications.py`. Commit the updated HTML together with the data. The site requires no server-side code or JavaScript.
