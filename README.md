# Chengshuo Du

Static academic homepage served by GitHub Pages. Open `index.html` directly or run `python -m http.server 8000 --bind 127.0.0.1` in this folder.

For SROT and SCOT, update the file at `pdf_source`. The renderer also copies it to the short `pdf` path for citations. Commit both copies when updating a manuscript.

Education is in `index.html`. Edit `publications.json` to update a paper. Its `pdf`, `code`, `talk`, and `poster` fields accept URLs or local paths and appear as links below the authors when provided. The optional `proceedings` field links the venue to the publication record. Store local PDFs in `papers/`, then run `python render_publications.py` and commit the updated HTML together with the data.
