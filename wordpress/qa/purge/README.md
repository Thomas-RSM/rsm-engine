# Trimmed Elementor stylesheet

`rsm-theme/assets/elementor.css` is Elementor's `custom-frontend.min.css` with the rules no page uses removed (55 KB to about 12 KB, Dec 12, 2026). The theme serves it in place of the original to visitors who are not signed in.

Rebuild it after an Elementor update or a new kind of widget:
1. Download every sitemap page into `html/`, strip `<style>` blocks into `clean/` (the pages carry the stylesheet inline, which would keep every rule).
2. Download `wp-content/uploads/elementor/css/custom-frontend.min.css` as `frontend.css`.
3. `npm install purgecss@6.0.0`, then `node purge-elementor.mjs` and copy `frontend.purged.css` to `rsm-theme/assets/elementor.css`.

The safelist keeps classes Elementor's scripts add after load (animations, lazy loading, sticky, lightbox, menus, active and open states).
