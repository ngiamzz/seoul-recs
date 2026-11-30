# Seoul Recommendations

Live at https://ngiamzz.github.io/seoul-recs/ (plain-text version: `/places.txt`).

To add or edit places, edit `places.js`. On push, a GitHub Action runs `build.py`, which regenerates `index.html` and `places.txt` (both are generated — don't edit by hand). Page layout and styles live in `template.html`.

Local preview: `python3 build.py && python3 -m http.server`, then open http://localhost:8000.
