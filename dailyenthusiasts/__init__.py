"""Daily Enthusiasts Consulting - AI Strategy Landing Page built with Reflex."""
from __future__ import annotations

from pathlib import Path

import reflex as rx

from .articles import ArticleRepository
from .site import SITE_CONTENT


# Initialize article repository
CONTENT_DIR = Path(__file__).parent.parent / "content" / "articles"
article_repo = ArticleRepository(CONTENT_DIR)


def hero_section() -> rx.Component:
    """Hero section with headline and trust card."""
    return rx.box(
        rx.flex(
            # Left side - main content
            rx.box(
                rx.text(
                    SITE_CONTENT["tagline"],
                    class_name="hero__eyebrow",
                ),
                rx.heading(
                    SITE_CONTENT["headline"],
                    as_="h1",
                    class_name="hero__headline",
                ),
                rx.text(
                    SITE_CONTENT["subhead"],
                    class_name="hero__tagline",
                ),
                rx.link(
                    SITE_CONTENT["cta_label"],
                    href="#contact",
                    class_name="button button--primary",
                ),
                class_name="hero__content",
            ),
            # Right side - trust card
            rx.box(
                rx.box(
                    rx.text("Recent wins", class_name="trust-card__label"),
                    rx.list(
                        *[rx.list.item(win) for win in SITE_CONTENT["wins"]],
                    ),
                    class_name="trust-card",
                ),
                class_name="hero__aside",
            ),
            direction="row",
            wrap="wrap",
            gap="2.5rem",
            width="100%",
        ),
        class_name="hero",
    )


def article_card(article) -> rx.Component:
    """Individual article card component."""
    return rx.box(
        rx.box(
            rx.text(article.formatted_date, class_name="card__date"),
            rx.cond(
                len(article.tags) > 0,
                rx.text(article.tags[0], class_name="card__tag"),
            ),
            class_name="card__meta",
        ),
        rx.heading(
            rx.link(
                article.title,
                href=f"/articles/{article.slug}",
            ),
            as_="h3",
            class_name="card__title",
        ),
        rx.text(article.summary, class_name="card__excerpt"),
        rx.link(
            "Read article →",
            href=f"/articles/{article.slug}",
            class_name="card__link",
        ),
        class_name="card",
        as_="article",
    )


def articles_section() -> rx.Component:
    """Articles section showing latest blog posts."""
    articles = article_repo.list_articles()

    return rx.box(
        rx.box(
            rx.heading("Latest Articles", as_="h2", id="articles-heading"),
            rx.text(
                "Explore how I approach AI strategy, product design, and practical implementation."
            ),
            class_name="section__header",
        ),
        rx.cond(
            len(articles) > 0,
            rx.box(
                *[article_card(article) for article in articles],
                class_name="cards",
            ),
            rx.text(
                "No articles published yet. Drop Markdown files into ",
                rx.code("content/articles"),
                " to get started.",
            ),
        ),
        class_name="section",
        as_="section",
        aria_labelledby="articles-heading",
    )


def contact_section() -> rx.Component:
    """Contact section with multiple contact methods."""
    return rx.box(
        rx.box(
            rx.heading("Let's build your AI advantage", as_="h2", id="contact-heading"),
            rx.text(
                "Reach out with your product goals or workflow challenges and I'll follow up within one business day."
            ),
            class_name="section__header",
        ),
        rx.box(
            *[
                rx.box(
                    rx.heading(channel["label"], as_="h3"),
                    rx.link(
                        channel["value"],
                        href=channel["href"],
                        target="_blank" if channel["href"].startswith("http") else None,
                        rel="noopener" if channel["href"].startswith("http") else None,
                    ),
                    class_name="contact__column",
                )
                for channel in SITE_CONTENT["contact"].values()
            ],
            class_name="contact",
        ),
        class_name="section section--highlight",
        as_="section",
        id="contact",
        aria_labelledby="contact-heading",
    )


def footer() -> rx.Component:
    """Footer component."""
    return rx.box(
        rx.text(
            f"© {SITE_CONTENT['footer_year']} {SITE_CONTENT['brand']}. All rights reserved."
        ),
        class_name="footer",
        as_="footer",
    )


def index() -> rx.Component:
    """Main landing page."""
    return rx.fragment(
        rx.html(
            "<head>"
            f"<title>{SITE_CONTENT['brand']} · {SITE_CONTENT['tagline']}</title>"
            '<meta charset="UTF-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            "</head>"
        ),
        hero_section(),
        rx.box(
            articles_section(),
            contact_section(),
            as_="main",
        ),
        footer(),
    )


class ArticleState(rx.State):
    """State for article detail page."""

    article_slug: str = ""
    article_title: str = ""
    article_html: str = ""
    article_date: str = ""
    article_tags: list[str] = []
    article_read_time: int = 0
    article_external_links: list = []
    article_found: bool = True

    def load_article(self, slug: str):
        """Load article by slug."""
        self.article_slug = slug
        article = article_repo.get_article(slug)

        if article:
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
        else:
            self.article_found = False


def article_detail() -> rx.Component:
    """Article detail page."""
    return rx.fragment(
        rx.html(
            "<head>"
            f'<title>{ArticleState.article_title} · {SITE_CONTENT["brand"]}</title>'
            '<meta charset="UTF-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            "</head>"
        ),
        rx.cond(
            ArticleState.article_found,
            rx.fragment(
                # Article hero
                rx.box(
                    rx.link("← Back to all articles", href="/", class_name="back-link"),
                    rx.cond(
                        len(ArticleState.article_tags) > 0,
                        rx.text(
                            " · ".join(ArticleState.article_tags),
                            class_name="article-hero__tag",
                        ),
                    ),
                    rx.heading(ArticleState.article_title, as_="h1"),
                    rx.box(
                        rx.text(ArticleState.article_date, class_name="article-hero__date"),
                        rx.text(" · "),
                        rx.text(f"{ArticleState.article_read_time} minute read"),
                        class_name="article-hero__meta",
                    ),
                    class_name="article-hero",
                    as_="header",
                ),
                # Article content
                rx.box(
                    rx.box(
                        rx.html(ArticleState.article_html),
                        class_name="article__content",
                    ),
                    rx.html("<hr>"),
                    rx.box(
                        rx.heading("Need help mapping your AI roadmap?", as_="h3"),
                        rx.text(
                            "I design high-signal discovery workshops, evaluate feasibility, and guide teams through responsible deployment."
                        ),
                        rx.link(
                            "Schedule a consultation",
                            href=SITE_CONTENT["contact"]["email"]["href"],
                            class_name="button button--primary",
                        ),
                        class_name="article-cta",
                        as_="section",
                    ),
                    class_name="article",
                    as_="main",
                ),
                footer(),
            ),
            rx.box(
                rx.heading("Article not found", as_="h1"),
                rx.link("← Back to home", href="/"),
                padding="4rem",
            ),
        ),
    )


# Create the app
app = rx.App(
    stylesheets=["/styles.css"],
)

# Add pages
app.add_page(index, route="/")
app.add_page(
    article_detail,
    route="/articles/[slug]",
    on_load=ArticleState.load_article,
)
