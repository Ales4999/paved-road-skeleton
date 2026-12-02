# paved-road-skeleton
Walking skeleton for the Python road: FastAPI on Cloudflare Python Workers. `GET /health` returns `{"status": "ok"}`.

- Gate: `uv run ruff check . && uv run pytest -q`
- Local: `uv run pywrangler dev` (needs node 20+)
- Deploy: GitHub Actions on merge to `main` (`uv run pywrangler deploy`), then a smoke test of `/health`.
