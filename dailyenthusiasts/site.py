"""Site content and configuration."""
from __future__ import annotations

from datetime import date

SITE_CONTENT = {
    "brand": "Daily Enthusiasts Consulting",
    "tagline": "AI Strategy Consultant",
    "headline": "Translate AI potential into measurable business outcomes.",
    "subhead": (
        "I partner with founders and product leaders to design, prototype, and launch AI solutions that deliver value fast."
    ),
    "cta_label": "Book a consultation",
    "contact": {
        "email": {
            "label": "Email",
            "value": "hello@dailyenthusiasts.com",
            "href": "mailto:hello@dailyenthusiasts.com",
        },
        "linkedin": {
            "label": "LinkedIn",
            "value": "linkedin.com/in/yourprofile",
            "href": "https://www.linkedin.com/in/yourprofile",
        },
        "calendly": {
            "label": "Calendly",
            "value": "Book a 30-minute intro call",
            "href": "https://calendly.com/yourname/intro-call",
        },
    },
    "wins": [
        "Launched an AI-powered insights dashboard for a SaaS startup",
        "Reduced manual review by 70% with tailored LLM automation",
        "Trained executive teams on responsible AI adoption",
    ],
    "footer_year": date.today().year,
}
