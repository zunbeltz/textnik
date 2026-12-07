from datetime import date

AUTHOR = "TeXtnik"
SITENAME = "Textnik"
SITEURL = ""  # overridden in publishconf.py
TIMEZONE = "Europe/Madrid"

PATH = "content"
PAGE_PATHS = ["pages"]
ARTICLE_PATHS = ["blog"]
STATIC_PATHS = ["data", "images"]
OUTPUT_SOURCES = False

# --- Languages -------------------------------------------------------------
# Spanish is the default; English and Basque are translations of every page.
DEFAULT_LANG = "es"
LANGUAGES = {"es": "Castellano", "en": "English", "eu": "Euskara"}
HTML_LANG = {"es": "es", "en": "en", "eu": "eu"}
OG_LOCALE = {"es": "es_ES", "en": "en_GB", "eu": "eu_ES"}
BLOG_LANGS = ["es", "eu"]
CONTACT_EMAIL = "textnik.typesetting@gmail.com"
SITE_DESCRIPTION = {
    "es": "Maquetación en LaTeX de libros, tesis y artículos; conversión de Word a LaTeX; tablas y figuras TikZ.",
    "en": "LaTeX typesetting of books, theses and papers; Word to LaTeX conversion; complex tables and TikZ figures.",
    "eu": "Liburuen, tesien eta artikuluen LaTeX maketazioa; Word-etik LaTeXera bihurketa; taula konplexuak eta TikZ irudiak.",
}

# --- URLs: /<lang>/<slug>/ -------------------------------------------------
PAGE_URL = PAGE_LANG_URL = "{lang}/{slug}/"
PAGE_SAVE_AS = PAGE_LANG_SAVE_AS = "{lang}/{slug}/index.html"
ARTICLE_URL = ARTICLE_LANG_URL = "{lang}/blog/{slug}/"
ARTICLE_SAVE_AS = ARTICLE_LANG_SAVE_AS = "{lang}/blog/{slug}/index.html"
# Articles use their language code as category, so each language gets its own
# blog index at /<lang>/blog/.
CATEGORY_URL = "{slug}/blog/"
CATEGORY_SAVE_AS = "{slug}/blog/index.html"
INDEX_SAVE_AS = ""  # root index.html is a hand-made language redirect page
DIRECT_TEMPLATES = ["index_redirect", "notfound"]
INDEX_REDIRECT_SAVE_AS = "index.html"
NOTFOUND_SAVE_AS = "404.html"
AUTHOR_SAVE_AS = ""
AUTHORS_SAVE_AS = ""
TAG_SAVE_AS = ""
TAGS_SAVE_AS = ""
CATEGORIES_SAVE_AS = ""
ARCHIVES_SAVE_AS = ""
HIDE_UNTRANSLATED_CONTENT = False

# --- Misc ------------------------------------------------------------------
THEME = "themes/textnik"
THEME_STATIC_PATHS = ["static"]
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None
DEFAULT_PAGINATION = False
TYPOGRIFY = False  # typogrify mangles Spanish/Basque quotes and is unmaintained
RELATIVE_URLS = True
MARKDOWN = {
    "extension_configs": {
        "markdown.extensions.codehilite": {"css_class": "highlight"},
        "markdown.extensions.extra": {},
        "markdown.extensions.meta": {},
    },
    "output_format": "html5",
}
EXTRA_PATH_METADATA = {"data/robots.txt": {"path": "robots.txt"}}
CURRENT_YEAR = date.today().year

PLUGINS = ["pelican.plugins.sitemap"]
SITEMAP = {
    "format": "xml",
    "priorities": {"articles": 0.5, "pages": 0.8, "indexes": 0.3},
    "changefreqs": {"articles": "monthly", "pages": "monthly", "indexes": "monthly"},
}
