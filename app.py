"""Vercel root entrypoint for the Clude FastAPI app.

Vercel's Python runtime serves a root-level app.py exporting `app` for
every route (the pattern that works for the DSA Flask app on Vercel).
api/index.py exists too, but on its own Vercel only exposes it at
/api/index, so /health and /v1/messages 404. This re-export makes the
same FastAPI app answer at the root paths.
"""

from api.app import app

__all__ = ["app"]
