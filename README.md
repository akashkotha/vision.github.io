# Vision Industries website

Static site for Vision Industries (KP Plus, KP Cem), hosted on GitHub Pages:
https://akashkotha.github.io/vision.github.io/

## Editing
- Pages: `index.html`, `products.html`, `kp-plus.html`, `kp-cem.html`, `about.html`, `contact.html`, `404.html`
- Menu and footer (shared by every page): `_partials/header.html`, `_partials/footer.html`
- Styles: `style.css` · Script: `script.js` · Images: `assets/img/` (WebP, keep each under ~150 KB)

After editing a page or a partial, run:

    python _tools/sync.py

This copies the menu/footer into every page, refreshes the SEO tags and rewrites `sitemap.xml`.

## When you buy a domain
1. Change `BASE` in `_tools/sync.py` and run it.
2. Update the URLs in `robots.txt`, `llms.txt` and the JSON-LD blocks in `kp-plus.html` / `kp-cem.html`.
3. Remove the `<base href>` line from `404.html`.
4. Add the domain in GitHub → Settings → Pages.
