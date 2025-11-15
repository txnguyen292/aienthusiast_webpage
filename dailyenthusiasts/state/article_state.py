"""Article state management."""
from __future__ import annotations

from pathlib import Path

import reflex as rx

from ..articles import ArticleRepository

# Initialize article repository
CONTENT_DIR = Path(__file__).parent.parent.parent / "content" / "articles"
article_repo = ArticleRepository(CONTENT_DIR)


class ArticleState(rx.State):
    """State for article detail page."""

    article_slug: str = ""
    article_title: str = ""
    article_html: str = ""
    article_date: str = ""
    article_tags: list[str] = []
    article_read_time: int = 0
    article_external_links: list[dict[str, str]] = []
    article_found: bool = True

    @rx.var
    def slug_from_route(self) -> str:
        """Get slug from route parameters."""
        return self.router.page.params.get("slug", "")

    def on_load(self) -> None:
        """Load article when page loads."""
        slug = self.slug_from_route
        if slug:
            self.load_article(slug)

    def load_article(self, slug: str) -> None:
        """
        Load article by slug.

        Args:
            slug: Article slug from URL
        """
        self.article_slug = slug
        article = article_repo.get_article(slug)

        if article:
            self._populate_article_data(article)
        else:
            self.article_found = False

    def _populate_article_data(self, article) -> None:
        """
        Populate state with article data.

        Args:
            article: Article object with all metadata
        """
        self.article_title = article.title
        self.article_html = article.html
        self.article_date = article.formatted_date
        self.article_tags = article.tags
        self.article_read_time = article.read_time_minutes
        self.article_external_links = [
            {"label": link.label, "href": link.href, "icon": link.icon}
            for link in article.external_links
        ]
        self.article_found = True
