"""Reflex configuration file."""

import reflex as rx

config = rx.Config(
    app_name="dailyenthusiasts",
    port=3000,
    backend_port=8000,
    disable_plugins=["reflex.plugins.sitemap.SitemapPlugin"],
)
