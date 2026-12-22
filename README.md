# FANOVA website

Bilingual (English / Arabic) static website for FANOVA, a management consultancy and training centre in Doha.

- `site/` – the built website (44 pages, EN + AR). This folder is what gets deployed.
- `src/` – build kit: `content.py` (all copy), `build.py` (page templates), `site.css`, `site.js`, `img.py` (photo grading).
- `recovered-v1/` – logo, favicon and font files used by the build.

## Rebuild

```bash
cd src
python3 img.py      # only when photos change
python3 build.py    # writes ../site
```

Preview locally: `cd site && python3 -m http.server 8765`, then open http://localhost:8765/en/index.html

Live site: the `site/` folder is published to the `gh-pages` branch. After a rebuild: `git subtree push --prefix site origin gh-pages`.
