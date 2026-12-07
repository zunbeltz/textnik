# TeXtnik site (Pelican 4, es / en / eu)

    python -m venv .venv && . .venv/bin/activate
    pip install -r requirements.txt
    pelican content -s pelicanconf.py -o output -r -l   # dev server on :8000
    SITEURL=https://example.org pelican content -s publishconf.py -o output   # production

* Every page lives in `content/pages/<lang>_<name>.md` with `Lang:` and the same `Slug:` in each language; Pelican links them as translations and the theme emits `hreflang`, language switcher and sitemap.
* Blog posts: `content/blog/`, set `:category:` to the language code (`es`, `eu`, `en`); same `slug` in each language links translations.
* `content/data/portfolio.pdf` must be copied from the old site (not included here).
* Settings: Settings > Pages > Source = "GitHub Actions". Set the real URL via `SITEURL` (workflow does it automatically).
