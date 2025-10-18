from __future__ import annotations

import os

from app import create_app


def _should_enable_debug() -> bool:
    debug_env = os.getenv("FLASK_DEBUG")
    if debug_env is None:
        return True
    return debug_env not in {"0", "false", "False"}


def main() -> None:
    app = create_app()
    debug = _should_enable_debug()
    host = os.getenv("FLASK_RUN_HOST", "127.0.0.1")
    port = int(os.getenv("FLASK_RUN_PORT", "5000"))
    app.run(debug=debug, use_reloader=debug, host=host, port=port)


if __name__ == "__main__":
    main()
