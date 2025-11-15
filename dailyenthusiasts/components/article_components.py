"""Article-related components."""
from __future__ import annotations

from pathlib import Path

import reflex as rx

from ..articles import Article, ArticleRepository
from ..site import SITE_CONTENT
from ..state.article_state import ArticleState

# Initialize article repository
CONTENT_DIR = Path(__file__).parent.parent.parent / "content" / "articles"
article_repo = ArticleRepository(CONTENT_DIR)


def article_card(article: Article) -> rx.Component:
    """
    Individual article card component.

    Args:
        article: Article object with metadata

    Returns:
        rx.Component: Article card with title, date, tags, and excerpt
    """
    return rx.box(
        _create_article_meta(article),
        _create_article_title(article),
        rx.text(article.summary, class_name="card__excerpt"),
        _create_article_link(article.slug),
        class_name="card",
        as_="article",
    )


def articles_section() -> rx.Component:
    """
    Articles section showing latest blog posts.

    Returns:
        rx.Component: Section with articles grid or empty state
    """
    articles = article_repo.list_articles()

    return rx.box(
        _create_articles_header(),
        rx.cond(
            len(articles) > 0,
            _create_articles_grid(articles),
            _create_empty_state(),
        ),
        class_name="section",
        as_="section",
        aria_labelledby="articles-heading",
    )


def external_link_button(link: dict) -> rx.Component:
    """
    Render an external link with icon.

    Args:
        link: Dict with label, href, and icon name

    Returns:
        rx.Component: Styled link button with icon
    """
    icon_svg = _get_icon_svg(link["icon"])

    return rx.link(
        rx.html(icon_svg),
        rx.text(link["label"], margin_left="0.5rem"),
        href=link["href"],
        target="_blank",
        rel="noopener noreferrer",
        class_name="external-link-button",
        display="inline-flex",
        align_items="center",
        padding="0.75rem 1.25rem",
        margin_right="0.75rem",
        margin_bottom="0.75rem",
        border="2px solid var(--color-border, #e5e7eb)",
        border_radius="0.5rem",
        text_decoration="none",
        color="var(--color-text, #1f2937)",
        font_weight="500",
        transition="all 0.2s",
        _hover={
            "border_color": "var(--color-accent, #2563eb)",
            "background": "var(--color-bg, #f7f7f9)",
        },
    )


def article_detail() -> rx.Component:
    """
    Article detail page.

    Returns:
        rx.Component: Full article page with content and CTA
    """
    return rx.fragment(
        _create_article_head(),
        rx.cond(
            ArticleState.article_found,
            _create_article_page(),
            _create_not_found(),
        ),
    )


# Private helper functions

def _create_article_meta(article: Article) -> rx.Component:
    """Create article metadata (date and tag)."""
    return rx.box(
        rx.text(article.formatted_date, class_name="card__date"),
        rx.cond(
            len(article.tags) > 0,
            rx.text(article.tags[0], class_name="card__tag"),
        ),
        class_name="card__meta",
    )


def _create_article_title(article: Article) -> rx.Component:
    """Create article title with link."""
    return rx.heading(
        rx.link(
            article.title,
            href=f"/articles/{article.slug}",
        ),
        as_="h3",
        class_name="card__title",
    )


def _create_article_link(slug: str) -> rx.Component:
    """Create 'Read article' link."""
    return rx.link(
        "Read article →",
        href=f"/articles/{slug}",
        class_name="card__link",
    )


def _create_articles_header() -> rx.Component:
    """Create articles section header."""
    return rx.box(
        rx.heading("Latest Articles", as_="h2", id="articles-heading"),
        rx.text(
            "Explore how I approach AI strategy, product design, "
            "and practical implementation."
        ),
        class_name="section__header",
    )


def _create_articles_grid(articles: list[Article]) -> rx.Component:
    """Create grid of article cards."""
    return rx.box(
        *[article_card(article) for article in articles],
        class_name="cards",
    )


def _create_empty_state() -> rx.Component:
    """Create empty state when no articles exist."""
    return rx.text(
        "No articles published yet. Drop Markdown files into ",
        rx.code("content/articles"),
        " to get started.",
    )


def _get_icon_svg(icon_name: str) -> str:
    """
    Get SVG markup for icon.

    Args:
        icon_name: Name of icon (medium, colab, etc.)

    Returns:
        str: SVG markup
    """
    icons = {
        "medium": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="20" height="20" role="img" aria-hidden="true">
  <rect width="64" height="64" rx="12" fill="#111"/>
  <path fill="#fff" d="M19.2 47H14V17h6l11.6 26.7L43.2 17H50v30h-5.6V26.6L36 47h-4.2L19.2 26.2z"/>
</svg>""",
        "colab": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="20" height="20" role="img" aria-hidden="true">
  <defs>
    <linearGradient id="colab-gradient" x1="0%" y1="50%" x2="100%" y2="50%">
      <stop offset="0%" stop-color="#ffb300"/>
      <stop offset="50%" stop-color="#ffb300"/>
      <stop offset="50%" stop-color="#f57c00"/>
      <stop offset="100%" stop-color="#f57c00"/>
    </linearGradient>
  </defs>
  <g fill="url(#colab-gradient)" transform="rotate(180 32 32)">
    <path d="M18.5 8C11.1 8 5 14.1 5 21.5v21c0 7.4 6.1 13.5 13.5 13.5S32 49.9 32 42.5v-21C32 14.1 25.9 8 18.5 8Zm0 10c2 0 3.5 1.5 3.5 3.5v21c0 2-1.5 3.5-3.5 3.5S15 44.5 15 42.5v-21C15 19.5 16.5 18 18.5 18Z"/>
    <path d="M45.5 8C52.9 8 59 14.1 59 21.5v21c0 7.4-6.1 13.5-13.5 13.5S32 49.9 32 42.5v-2.75h10V42.5c0 2 1.5 3.5 3.5 3.5s3.5-1.5 3.5-3.5v-21c0-2-1.5-3.5-3.5-3.5S42 19.5 42 21.5V24H32v-2.5C32 14.1 38.1 8 45.5 8Z"/>
  </g>
</svg>""",
    }
    return icons.get(icon_name, "")


def _create_article_head() -> rx.Component:
    """Create article page head with meta tags."""
    return rx.html(
        "<head>"
        f'<title>{ArticleState.article_title} · '
        f'{SITE_CONTENT["brand"]}</title>'
        '<meta charset="UTF-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<link rel="icon" type="image/svg+xml" href="/favicon.svg">'
        '<meta name="description" content="Read insights on AI strategy '
        'and implementation.">'
        '<meta property="og:type" content="article">'
        f'<meta property="og:site_name" content="{SITE_CONTENT["brand"]}">'
        '<meta name="twitter:card" content="summary_large_image">'
        '<meta name="robots" content="index, follow">'
        "</head>"
    )


def _create_article_page() -> rx.Component:
    """Create complete article page."""
    return rx.fragment(
        _create_article_hero(),
        _create_article_content(),
        rx.box(
            rx.text(
                f"© {SITE_CONTENT['footer_year']} "
                f"{SITE_CONTENT['brand']}. All rights reserved."
            ),
            class_name="footer",
            as_="footer",
        ),
    )


def _create_article_hero() -> rx.Component:
    """Create article hero section."""
    return rx.box(
        rx.link(
            "← Back to all articles",
            href="/",
            class_name="back-link"
        ),
        rx.cond(
            ArticleState.article_tags.length() > 0,
            rx.text(
                ArticleState.article_tags.join(" · "),
                class_name="article-hero__tag",
            ),
        ),
        rx.heading(ArticleState.article_title, as_="h1"),
        _create_article_hero_meta(),
        class_name="article-hero",
        as_="header",
    )


def _create_article_hero_meta() -> rx.Component:
    """Create article hero metadata."""
    return rx.box(
        rx.text(
            ArticleState.article_date,
            class_name="article-hero__date"
        ),
        rx.text(" · "),
        rx.text(f"{ArticleState.article_read_time} minute read"),
        class_name="article-hero__meta",
    )


def _create_article_content() -> rx.Component:
    """Create article content section."""
    return rx.box(
        rx.box(
            rx.html(ArticleState.article_html),
            class_name="article__content",
        ),
        _create_external_links_section(),
        rx.html("<hr>"),
        _create_article_cta(),
        class_name="article",
        as_="main",
    )


def _create_external_links_section() -> rx.Component:
    """Create external links section if links exist."""
    return rx.cond(
        ArticleState.article_external_links.length() > 0,
        rx.box(
            rx.heading(
                "Related Resources",
                as_="h3",
                margin_bottom="1rem"
            ),
            rx.box(
                rx.foreach(
                    ArticleState.article_external_links,
                    external_link_button,
                ),
                display="flex",
                flex_wrap="wrap",
            ),
            margin_top="2rem",
            margin_bottom="2rem",
        ),
    )


def _create_article_cta() -> rx.Component:
    """Create article CTA section."""
    return rx.box(
        rx.heading("Need help mapping your AI roadmap?", as_="h3"),
        rx.text(
            "I design high-signal discovery workshops, evaluate "
            "feasibility, and guide teams through responsible deployment."
        ),
        rx.link(
            "Schedule a consultation",
            href=SITE_CONTENT["contact"]["email"]["href"],
            class_name="button button--primary",
        ),
        class_name="article-cta",
        as_="section",
    )


def _create_not_found() -> rx.Component:
    """Create 404 not found page."""
    return rx.box(
        rx.heading("Article not found", as_="h1"),
        rx.link("← Back to home", href="/"),
        padding="4rem",
    )
