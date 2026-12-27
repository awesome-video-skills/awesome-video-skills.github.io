# Awesome Video website

The website for [Awesome Video](https://github.com/awesome-video-skills/awesome-video-skills), a free video skill for Claude Code: https://awesome-video-skills.github.io/

Edit `build.py` or the files in `src/`, then run `python3 build.py`. GitHub Pages serves `docs/`.

- `src/film.sh ../awesome-video-skills/examples/one-dot` packs the live film into `src/film.html`, which `build.py` puts in the home page.
- `src/guides.py` holds the three film guides and the 404 page.
- `src/fonts.sh FONT_FOLDER` makes the small web fonts. Archivo is used under the SIL Open Font License; see `docs/fonts/`.
