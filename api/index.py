"""Vercel entrypoint for the Clude FastAPI app.

Vercel's Python runtime serves api/index.py as a serverless function.
The app itself lives in the api/ package (api/app.py), so this file
just re-exports it. NOTE: api/ is ALSO the repo's own package, so Vercel
will scan the other api/*.py files too — if the build complains about
them, the fallback is a root-level main.py/app.py entrypoint (the pattern
that worked for the DSA Flask app on Vercel).
"""

from api.app import app

__all__ = ["app"]
