"""Article repository for loading and managing content."""
from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import datetime, date as date_type
from pathlib import Path
from typing import Iterable, Optional

import markdown
import yaml


ARTICLE_EXTENSIONS = {".md", ".markdown"}


@dataclass(slots=True)
class ExternalLink:
    label: str
    href: str
    icon: str | None = None
    description: str | None = None


@dataclass(slots=True)
class Article:
    slug: str
    title: str
    summary: str
    published_at: datetime
    tags: list[str]
    html: str
    read_time_minutes: int
    formatted_date: str
    source_path: Path
    external_links: list[ExternalLink]


class ArticleRepository:
    def __init__(self, content_dir: Path) -> None:
        self._content_dir = content_dir
        self._ensure_directory()

    def list_articles(self) -> list[Article]:
        articles = [self._load_article(path) for path in self._article_files()]
        return sorted(
            (article for article in articles if article),
            key=lambda art: art.published_at,
            reverse=True,
        )

    def get_article(self, slug: str) -> Optional[Article]:
        for article in self.list_articles():
            if article.slug == slug:
                return article
        return None

    def _article_files(self) -> Iterable[Path]:
        if not self._content_dir.exists():
            return []
        yield from sorted(
            (path for path in self._content_dir.glob("**/*") if path.suffix in ARTICLE_EXTENSIONS),
            key=lambda path: path.stem.lower(),
        )

    def _load_article(self, path: Path) -> Optional[Article]:
        try:
            raw_text = path.read_text(encoding="utf-8")
        except FileNotFoundError:
            return None

        metadata, body = self._split_front_matter(raw_text)
        if not metadata:
            return None

        title = metadata.get("title") or path.stem.replace("-", " ").title()
        slug = metadata.get("slug") or self._slugify(path.stem)
        summary = metadata.get("summary") or self._build_summary(body)
        tags_raw = metadata.get("tags") or []
        if isinstance(tags_raw, str):
            tags = [tags_raw]
        elif isinstance(tags_raw, (list, tuple)):
            tags = [str(tag) for tag in tags_raw]
        else:
            tags = []
        external_links = self._build_external_links(metadata.get("external_links"))
        published_str = metadata.get("date") or metadata.get("published_at")

        if published_str:
            try:
                published_at = self._parse_date(published_str)
            except ValueError:
                # Fall back to file timestamp if the provided date is unrecognized.
                published_at = datetime.fromtimestamp(path.stat().st_mtime)
        else:
            published_at = datetime.fromtimestamp(path.stat().st_mtime)
        formatted_date = published_at.strftime("%b %d, %Y")
        html = markdown.markdown(body, extensions=["fenced_code", "tables"])
        read_time_minutes = self._estimate_read_time(body)

        return Article(
            slug=slug,
            title=title,
            summary=summary,
            published_at=published_at,
            formatted_date=formatted_date,
            tags=tags,
            html=html,
            read_time_minutes=read_time_minutes,
            source_path=path,
            external_links=external_links,
        )

    def _split_front_matter(self, text: str) -> tuple[dict, str]:
        if text.startswith("---"):
            _, remainder = text.split("---", 1)
            front, separator, body = remainder.partition("\n---")
            if separator:
                front = front.strip()
                try:
                    metadata = yaml.safe_load(front) or {}
                except yaml.YAMLError:
                    metadata = {}
                body = body.lstrip("\n")
                return metadata, body
        return {}, text

    def _build_external_links(self, raw_links: object) -> list[ExternalLink]:
        if not raw_links:
            return []
        links: list[ExternalLink] = []
        if isinstance(raw_links, dict):
            raw_links = [raw_links]
        if isinstance(raw_links, (list, tuple)):
            for item in raw_links:
                if not isinstance(item, dict):
                    continue
                href = item.get("href")
                label = item.get("label")
                if not href or not label:
                    continue
                link = ExternalLink(
                    label=str(label),
                    href=str(href),
                    icon=item.get("icon"),
                    description=item.get("description"),
                )
                links.append(link)
        return links

    @staticmethod
    def _slugify(value: str) -> str:
        normalized = re.sub(r"[^a-zA-Z0-9]+", "-", value.lower())
        return normalized.strip("-")

    @staticmethod
    def _estimate_read_time(body: str) -> int:
        words = re.findall(r"\w+", body)
        minutes = max(1, round(len(words) / 200))
        return minutes

    @staticmethod
    def _build_summary(body: str) -> str:
        paragraphs = [line.strip() for line in body.split("\n") if line.strip()]
        return paragraphs[0] if paragraphs else ""

    @staticmethod
    def _parse_date(raw_date: str | datetime | date_type) -> datetime:
        if isinstance(raw_date, datetime):
            return raw_date
        if isinstance(raw_date, date_type):
            return datetime.combine(raw_date, datetime.min.time())
        if not isinstance(raw_date, str):
            raw_date = str(raw_date)

        formats = (
            "%Y-%m-%d",
            "%Y/%m/%d",
            "%d-%m-%Y",
            "%b %d, %Y",   # Jan 16, 2025
            "%B %d, %Y",   # January 16, 2025
            "%d %b %Y",
            "%d %B %Y",
        )
        for fmt in formats:
            try:
                return datetime.strptime(raw_date, fmt)
            except ValueError:
                continue
        try:
            return datetime.fromisoformat(raw_date)
        except ValueError as exc:
            raise ValueError(f"Unrecognized date format: {raw_date}") from exc

    def _ensure_directory(self) -> None:
        self._content_dir.mkdir(parents=True, exist_ok=True)
