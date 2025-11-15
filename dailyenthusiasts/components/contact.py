"""Contact section component."""
from __future__ import annotations

import reflex as rx

from ..site import SITE_CONTENT


def contact_section() -> rx.Component:
    """
    Contact section with multiple contact methods.

    Returns:
        rx.Component: Contact section with email, LinkedIn, and Calendly
    """
    return rx.box(
        _create_contact_header(),
        _create_contact_channels(),
        class_name="section section--highlight",
        as_="section",
        id="contact",
        aria_labelledby="contact-heading",
    )


def _create_contact_header() -> rx.Component:
    """
    Create contact section header.

    Returns:
        rx.Component: Section header with title and description
    """
    return rx.box(
        rx.heading(
            "Let's build your AI advantage",
            as_="h2",
            id="contact-heading"
        ),
        rx.text(
            "Reach out with your product goals or workflow challenges "
            "and I'll follow up within one business day."
        ),
        class_name="section__header",
    )


def _create_contact_channels() -> rx.Component:
    """
    Create contact channels grid.

    Returns:
        rx.Component: Grid of contact methods
    """
    return rx.box(
        *[
            _create_contact_channel(channel)
            for channel in SITE_CONTENT["contact"].values()
        ],
        class_name="contact",
    )


def _create_contact_channel(channel: dict) -> rx.Component:
    """
    Create individual contact channel.

    Args:
        channel: Contact channel dict with label, value, and href

    Returns:
        rx.Component: Single contact channel display
    """
    return rx.box(
        rx.heading(channel["label"], as_="h3"),
        rx.link(
            channel["value"],
            href=channel["href"],
            target="_blank" if channel["href"].startswith("http") else None,
            rel="noopener" if channel["href"].startswith("http") else None,
        ),
        class_name="contact__column",
    )
