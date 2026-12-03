"""Vercel entrypoint: public evidence only; never instantiate the private SQLite app."""
try:
    from deploy.vercel_app import app
except Exception as exc:
    import traceback
    from flask import Flask, jsonify
    app = Flask(__name__)
    _startup_error = f"{type(exc).__name__}: {exc}"
    _startup_trace = traceback.format_exc(limit=5)

    @app.route("/", defaults={"path": ""})
    @app.route("/<path:path>")
    def _startup_failed(path):
        return jsonify(status="startup_error", error=_startup_error, trace=_startup_trace), 500
