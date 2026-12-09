# CVNEngine+ website

Plain static site (HTML + CSS + a little JS). No framework, no build server needed.

- Readable sources are in `src/`: page bodies (`*.html`), `style.css`, `site.js`, `release-notes.md`.
  `python3 src/build.py` wraps the pages with the shared top bar and footer and writes minified
  `index.html`, `download.html`, `plugins.html`, `docs.html`, `assets/style.css` and `assets/site.js`.
  Edit `src/`, never the built files. Needs `pip install markdown minify-html rjsmin rcssmin`.
- `updates/feed.json` is the launcher's update feed (shape from `vn-engine/docs/PLUGINS-AND-UPDATES.md`).
  Point the engine at it with `launcher.json`: `{ "update_feed_url": "https://<site>/updates/feed.json",
  "plugin_website_url": "https://<site>/plugins.html" }`.
- Everything users download is served from this site: `downloads/` holds the installer the Download page
  offers, `updates/` holds the launcher's feed and the installer it points at. (Files must stay under 100 MB.)
- `plugins/*.zip` are the plugin downloads.

## Releasing a new engine version
1. Put `CVNEngine-X.Y.Z-Setup.exe` in `updates/` (and in `downloads/` with its .zip, removing the old ones).
2. `sha256sum` it, put version, notes, url and sha256 in `updates/feed.json`.
3. Update the version, size and hash on `src/download.html`, the footer in `src/build.py` and `src/release-notes.md`, then run the build.
Launchers older than X.Y.Z then show "Update to X.Y.Z".

Preview locally: `python3 -m http.server` in this folder, open http://localhost:8000. `?theme=light` forces light mode.

Copyright (c) 2026 Covex. All rights reserved. See LICENSE.
