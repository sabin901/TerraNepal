"""Vercel entrypoint: public evidence only; never instantiate the private SQLite app."""
try:
    from deploy.vercel_app import app
except BaseException as exc:
    import json
    import traceback
    _body = json.dumps({
        "status": "startup_error",
        "error": f"{type(exc).__name__}: {exc}",
        "trace": traceback.format_exc(limit=6),
    }).encode("utf-8")

    def app(environ, start_response):
        start_response("500 Internal Server Error", [
            ("Content-Type", "application/json; charset=utf-8"),
            ("Content-Length", str(len(_body))),
        ])
        return [_body]
