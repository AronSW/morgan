# morgan

Website for https://morgan.werkland.no, built from `site/` and `konserter/` and published to GitHub Pages by `.github/workflows/pages.yml` on pushes to `main`.
The published result is plain static files: to move it to another web server, build `_site/` (see below) and copy its contents.

## Pages
`site/` holds one folder per page, sharing `style.css` and the same menu: forside (`index.html`), `biografi/`, `lytt-og-se/`, `konserter/` (upcoming concerts + the gallery below), `presse/`, `undervisning/`, `kontakt/`.
The text is lorem ipsum and the grey boxes (`.plassholder`) mark where photos and videos go, until Morgan's real content arrives.

## One-time setup
1. **Settings → Pages → Build and deployment → Source:** GitHub Actions.
2. **Settings → Pages → Custom domain:** `morgan.werkland.no`, then tick **Enforce HTTPS** once the certificate is issued.
3. DNS at the registrar for werkland.no: CNAME `morgan` → `aronsw.github.io`.

## Konsertgalleri
https://morgan.werkland.no/konserter/ is built from the `konserter/` folder: one subfolder per concert (`YYYY-MM-DD Title`) with pictures, short video files, an optional `videoer.txt` (YouTube/Vimeo links) and `info.txt` (description).
How-to in Norwegian for Morgan: [konserter/README.md](konserter/README.md).

On deploy, `scripts/bygg_galleri.py` resizes the pictures (2000 px plus 600 px thumbnails, EXIF rotation, HEIC to JPEG) and writes `konserter/media.js` into the published copy, `_site/`. The published result is still plain static files.

Preview locally with the gallery:
```
pip install pillow pillow-heif
rm -rf _site && cp -r site _site && python3 scripts/bygg_galleri.py konserter _site/konserter
python3 -m http.server -d _site 8000
```

Morgan needs a GitHub account with write access to this repo (Settings → Collaborators → Add people).
Limits: the GitHub web upload takes files up to 25 MB, git rejects files over 100 MB, and the repo should stay well under 1 GB, so concert videos belong on YouTube or Vimeo.
