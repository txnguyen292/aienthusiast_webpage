"""Layout components (header, footer, etc.)."""
from __future__ import annotations

import reflex as rx

from ..site import SITE_CONTENT


def footer() -> rx.Component:
    """
    Site footer component.

    Returns:
        rx.Component: Footer with copyright notice
    """
    copyright_text = (
        f"© {SITE_CONTENT['footer_year']} "
        f"{SITE_CONTENT['brand']}. All rights reserved."
    )

    return rx.box(
        rx.text(copyright_text),
        class_name="footer",
        as_="footer",
    )
