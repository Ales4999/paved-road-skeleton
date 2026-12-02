"""Cloudflare Python Workers entry point. Keep Workers-specific code in this file only."""

from workers import asgi

from app import app

Default = asgi.entrypoint(app)
