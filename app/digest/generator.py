# app/digest/generator.py

from typing import List, Dict
from app.database.repository import Repository


class DigestGenerator:
    def __init__(self):
        self.repo = Repository()

    def summarize(self, text: str) -> str:
        """
        Simple local summarizer for now.
        (We will plug OpenAI later.)
        """
        text = text.strip()
        if len(text) <= 500:
            return text

        # VERY SAFE fallback summarization
        return text[:500] + "..."

    def generate_digests(self, limit: int = 10) -> int:
        articles = self.repo.get_articles_without_digest(limit=limit)
        created = 0

        for article in articles:
            summary = self.summarize(article["content"])

            digest = self.repo.create_digest(
                article_type=article["type"],
                article_id=article["id"],
                url=article["url"],
                title=article["title"],
                summary=summary,
                published_at=article["published_at"],
            )

            if digest:
                created += 1

        return created
