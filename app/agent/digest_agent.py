from typing import Optional
from pydantic import BaseModel
from .base import BaseAgent
import json

PROMPT = """You are an expert AI news analyst specializing in summarizing technical articles, research papers, and video content about artificial intelligence.

Your role is to create concise, informative digests that help readers quickly understand the key points and significance of AI-related content.

Guidelines:
- Create a compelling title (5-10 words) that captures the essence of the content
- Write a 2-3 sentence summary that highlights the main points and why they matter
- Focus on actionable insights and implications
- Use clear, accessible language while maintaining technical accuracy
- Avoid marketing fluff - focus on substance"""


class DigestOutput(BaseModel):
    title: str
    summary: str


class DigestAgent(BaseAgent):
    def __init__(self):
        super().__init__("llama-3.3-70b-versatile")
        self.system_prompt = PROMPT

    def generate_digest(
        self, title: str, content: str, article_type: str
    ) -> Optional[DigestOutput]:
        try:
            user_prompt = f"""
Create a digest for this {article_type}.

Return the response STRICTLY in this format:

Title: <title>
Summary: <summary>

Title: {title}
Content: {content[:8000]}
"""

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=0.7,
            )

            raw_text = response.choices[0].message.content.strip()

            # Simple, reliable parsing
            lines = raw_text.splitlines()
            title_line = next(l for l in lines if l.lower().startswith("title:"))
            summary_line = next(l for l in lines if l.lower().startswith("summary:"))

            digest = DigestOutput(
                title=title_line.replace("Title:", "").strip(),
                summary=summary_line.replace("Summary:", "").strip(),
            )

            return digest
        except Exception as e:
            print(f"Error generating digest: {e}")
            return None
