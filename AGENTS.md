# Notes for coding agents

Personal academic site for Julia Gersey. Jekyll on GitHub Pages with the
`yaoyao-liu/minimal-light` remote theme, heavily customized.

Julia handles git (commits and pushes) herself. Don't commit or push unless asked.

## Where things live

- **Homepage**: `index.md` uses `_layouts/homepage.html`. It's the only page on that layout.
- **Nav bar**: `_includes/topnav.html`, shared by the homepage and `press.html`.
- **Profile block** (photo, title, department, email, icons): `_includes/profile.html`.
  The values come from `_config.yml` (`position`, `department`, `affiliation`, `email`, ...).
- **Publications**: data in `_data/publications.yml`, markup in `_includes/publications.md`.
  `conference_short` (acronym + year, e.g. `SenSys 2025`) is shown in square brackets before the full `conference` name (which has no year), in the same gray as the rest of the line. Don't append the `type` (Poster, Demo, ...) to it; Julia removed that.
- **News**: `_includes/news.md`. The nav's "News" link targets its auto id `#recent-news`.
- **Press page**: `press.html`. It's mostly standalone, with articles in a JS array.
  Its front matter (`---`/`---`) is required so the shared nav include works.
  Add `fit: 'contain'` to an article whose image is a logo or wide graphic.

## CSS: put changes in `assets/css/layout-wide.css`

- `layout-wide.css` loads last on the homepage and the press page. Put style
  changes here.
- **Gotcha:** a local `jekyll serve` writes a theme-compiled
  `_site/assets/css/publications.css` that ignores edits to
  `assets/css/publications.css`. A fresh `jekyll build -d <dir>` *does* use the
  repo file, so a scratch build can look right while Julia's preview doesn't.
  So all publication styles are duplicated in `layout-wide.css`.
- To check what Julia actually sees, inspect `_site/assets/css/*.css` from the
  running server, or copy that stale `_site` file into your test build first.
- Stylesheet links carry `?v={{ site.time | date: "%s" }}` to defeat browser
  caching. Keep that on any new local stylesheet.
- `html { zoom: 1.1 }` applies at widths of 1000px and up (Julia preferred 110%).
  Phones stay at 100%.

## Publication thumbnails

- Originals stay in `assets/img/`. Never edit them.
- 16:9 copies are in `assets/img/thumbs/`, referenced by `thumbnail:` in the YAML.
  Regenerate them with `python3 scripts/make_thumbs.py`. It trims blank borders,
  then scales each image to touch two opposite edges. Diagrams are padded with
  their own edge color, and photos get a blurred fill.
- Some thumbnails are hand-picked, for example `thumbs/sniffing.png`. The script
  only writes files named after the `image:` entries, so it leaves those alone.

## Look Julia has approved (don't change without asking)

- Publication titles are dark navy `#002D72` (dark mode `rgb(36,150,203)`),
  weight 600, `1.2rem`.
- Publication images are 300px wide, 16:9, with a light-gray 1px outline,
  rounded corners and a shadow. Title tops align with image tops
  (`.col-sm-9 { padding-top: 4px }`).
- Profile text under the photo, left-aligned: navy bold title with a rule
  under it, then gray department/university, then a small monospace email.
- Affiliation logos span the bio width. In dark mode they sit on white panels.

## Verifying changes

Build to a scratch dir and screenshot with headless Chrome. Julia's Windows
Chrome is at `/mnt/c/Program Files/Google/Chrome/Application/chrome.exe`.
Serve with `python3 -m http.server --bind 0.0.0.0` so Windows can reach
`localhost`. Use a fresh `--user-data-dir` each time, or cached CSS will fool you.
Check light mode, dark mode (`--blink-settings=preferredColorScheme=0` on
Chromium), and a narrow width (headless windows can't go below about 500px).
