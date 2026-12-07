import os
import sys

sys.path.append(os.curdir)
from pelicanconf import *  # noqa: F401,F403

# Set to your real Pages URL (custom domain or https://textnik.github.io/<repo>)
SITEURL = os.environ.get("SITEURL", "https://textnik.github.io")
RELATIVE_URLS = False
DELETE_OUTPUT_DIRECTORY = True
