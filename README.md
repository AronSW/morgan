# morgan

Website for https://morgan.werkland.no, published from `site/` to GitHub Pages by `.github/workflows/pages.yml` on pushes to `main`.
Plain static HTML, no build step: to move it to another web server, copy the contents of `site/`.

## One-time setup
1. **Settings → Pages → Build and deployment → Source:** GitHub Actions.
2. **Settings → Pages → Custom domain:** `morgan.werkland.no`, then tick **Enforce HTTPS** once the certificate is issued.
3. DNS at the registrar for werkland.no: CNAME `morgan` → `aronsw.github.io`.

## Konsertgalleri (`site/konserter/`)
The page https://morgan.werkland.no/konserter/ shows pictures and videos per concert. Everything it shows is listed in `site/konserter/media.js`; the page reads that list, so no HTML needs editing.

To add a concert:
1. Put the pictures in `site/konserter/bilder/` (JPG, scaled down to about 2000 px, a few MB each at most).
2. Upload videos to YouTube (can be *Unlisted*) or Vimeo and note the video ID. Only short clips belong in `site/konserter/video/`: GitHub rejects files over 100 MB and the whole repo should stay well under 1 GB.
3. Copy the commented example in `media.js`, fill in title, date, place, pictures and videos, and commit to `main`. The site redeploys in about a minute.

All of this can be done in the GitHub web UI (*Add file → Upload files* for the pictures, the pencil icon for `media.js`).
