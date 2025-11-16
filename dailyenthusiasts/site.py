"""Site content and configuration."""
from __future__ import annotations

from datetime import date

SITE_CONTENT = {
    "brand": "Daily Enthusiasts Consulting",
    "tagline": "AI Strategy Consultant",
    "headline": "Translate AI Potential into Measurable Business Outcomes",
    "subhead": (
        "AI strategy consultant helping companies turn exploration into production systems. "
        "Previously delivered AI initiatives at Uber, Dropbox, Elevance Health, and UnitedHealth Group."
    ),
    "cta_label": "Get in touch",
    "contact": {
        "email": {
            "label": "Email",
            "value": "hello@dailyenthusiasts.com",
            "href": "mailto:hello@dailyenthusiasts.com",
        },
    },
    "wins": [
        "Led AI prototype → production pipeline for Fortune 15 healthcare platform",
        "Designed ML evaluation framework for mobility tech at Uber",
        "Architected GenAI integration strategy for enterprise SaaS platform",
        "Built responsible AI governance for healthcare data products (300M+ members)",
    ],
    "footer_year": date.today().year,
}
