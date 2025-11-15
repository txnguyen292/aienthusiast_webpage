"""Daily Enthusiasts Consulting - AI Strategy Landing Page.

Built with Reflex - A pure Python web framework.
"""
from __future__ import annotations

import reflex as rx

from .components import (
    article_detail,
    articles_section,
    contact_section,
    footer,
    hero_section,
)
from .site import SITE_CONTENT
from .state import ArticleState


def index() -> rx.Component:
    """
    Main landing page.

    Returns:
        rx.Component: Complete homepage with hero, articles, and contact
    """
    site_url = "https://dailyenthusiasts.com"
    page_title = f"{SITE_CONTENT['brand']} · {SITE_CONTENT['tagline']}"
    description = (
        "AI Strategy Consultant helping founders and product leaders "
        "translate AI potential into measurable business outcomes through "
        "discovery workshops, prototyping, and responsible deployment."
    )

    return rx.fragment(
        _create_index_head(site_url, page_title, description),
        hero_section(),
        rx.box(
            articles_section(),
            contact_section(),
            as_="main",
        ),
        footer(),
    )


def _create_index_head(
    site_url: str,
    page_title: str,
    description: str
) -> rx.Component:
    """
    Create head section for index page.

    Args:
        site_url: Base URL of the site
        page_title: Page title for browser tab
        description: Meta description for SEO

    Returns:
        rx.Component: HTML head with all meta tags
    """
    return rx.html(
        "<head>"
        f"<title>{page_title}</title>"
        '<meta charset="UTF-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<link rel="icon" type="image/svg+xml" href="/favicon.svg">'
        f'<meta name="description" content="{description}">'
        # Open Graph / Facebook
        '<meta property="og:type" content="website">'
        f'<meta property="og:url" content="{site_url}/">'
        f'<meta property="og:title" content="{page_title}">'
        f'<meta property="og:description" content="{description}">'
        f'<meta property="og:site_name" content="{SITE_CONTENT["brand"]}">'
        # Twitter
        '<meta name="twitter:card" content="summary_large_image">'
        f'<meta name="twitter:url" content="{site_url}/">'
        f'<meta name="twitter:title" content="{page_title}">'
        f'<meta name="twitter:description" content="{description}">'
        # Additional SEO
        '<meta name="robots" content="index, follow">'
        f'<link rel="canonical" href="{site_url}/">'
        "</head>"
    )


# Create the app
app = rx.App(
    stylesheets=["/styles-ai-forward.css"],
)

# Add pages
app.add_page(index, route="/")
app.add_page(
    article_detail,
    route="/articles/[slug]",
    on_load=ArticleState.on_load,
)
