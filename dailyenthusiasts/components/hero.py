"""Hero section component."""
from __future__ import annotations

import reflex as rx

from ..site import SITE_CONTENT


def hero_section() -> rx.Component:
    """
    Hero section with headline and trust card.

    Returns:
        rx.Component: Hero section with main content and trust card
    """
    return rx.box(
        rx.flex(
            # Left side - main content
            _create_hero_content(),
            # Right side - trust card
            _create_trust_card(),
            direction="row",
            wrap="wrap",
            gap="2.5rem",
            width="100%",
        ),
        class_name="hero",
    )


def _create_hero_content() -> rx.Component:
    """
    Create main hero content section.

    Returns:
        rx.Component: Hero content with tagline, headline, and CTA
    """
    return rx.box(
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
    )


def _create_trust_card() -> rx.Component:
    """
    Create trust card with recent wins.

    Returns:
        rx.Component: Trust card displaying recent wins
    """
    return rx.box(
        rx.box(
            rx.text("Recent wins", class_name="trust-card__label"),
            rx.list(
                *[
                    rx.list.item(win)
                    for win in SITE_CONTENT["wins"]
                ],
            ),
            class_name="trust-card",
        ),
        class_name="hero__aside",
    )
