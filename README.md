# morgan

Website for https://morgan.werkland.no, published from `site/` to GitHub Pages by `.github/workflows/pages.yml` on pushes to `main`.
Plain static HTML, no build step: to move it to another web server, copy the contents of `site/`.

## One-time setup
1. **Settings → Pages → Build and deployment → Source:** GitHub Actions.
2. **Settings → Pages → Custom domain:** `morgan.werkland.no`, then tick **Enforce HTTPS** once the certificate is issued.
3. DNS at the registrar for werkland.no: CNAME `morgan` → `aronsw.github.io`.
