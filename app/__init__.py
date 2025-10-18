from __future__ import annotations

from pathlib import Path
from typing import Any

from flask import Flask, render_template, abort

from .articles import ArticleRepository
from .site import SITE_CONTENT


def create_app(config: dict[str, Any] | None = None) -> Flask:
    app = Flask(__name__, template_folder="../templates", static_folder="../static")

    if config:
        app.config.update(config)
    else:
        # Default to development-friendly settings when no explicit config is provided.
        app.config.setdefault("ENV", "development")

    if app.config.get("ENV") == "development":
        app.config.setdefault("TEMPLATES_AUTO_RELOAD", True)

    content_dir = Path(app.root_path).parent / "content" / "articles"
    repository = ArticleRepository(content_dir)

    @app.route("/")
    def index() -> str:
        articles = repository.list_articles()
        return render_template(
            "index.html",
            site=SITE_CONTENT,
            articles=articles,
        )

    @app.route("/articles/<slug>")
    def article(slug: str) -> str:
        article_obj = repository.get_article(slug)
        if not article_obj:
            abort(404)
        return render_template(
            "article.html",
            site=SITE_CONTENT,
            article=article_obj,
        )

    return app
