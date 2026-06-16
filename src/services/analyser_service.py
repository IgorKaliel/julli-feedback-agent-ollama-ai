import json

import httpx
from loguru import logger

from src.core.config import settings
from src.schemas.feedback_schema import AnalysisData, Insight

_PROMPT_TEMPLATE = """\
Você é um analista estratégico de dados de clientes. Analise os feedbacks abaixo e retorne \
SOMENTE um JSON válido com esta estrutura exata (severity é um inteiro de 1 a 10):

{{"sentiment_summary":"string","top_insights":[{{"issue":"string","severity":5,"evidence":"string"}}],"strategic_recommendation":"string"}}

Contexto do negócio: {context}

Feedbacks:
{feedbacks}

Retorne APENAS o JSON em uma linha, sem texto adicional, sem markdown."""


async def analyse_feedbacks(feedbacks: list[str], context: str) -> AnalysisData:
    prompt = _PROMPT_TEMPLATE.format(
        context=context,
        feedbacks="\n".join(f"- {f}" for f in feedbacks),
    )

    try:
        async with httpx.AsyncClient(timeout=120.0) as client:
            response = await client.post(
                f"{settings.OLLAMA_BASE_URL}/api/generate",
                json={"model": settings.OLLAMA_MODEL, "prompt": prompt, "stream": False},
            )
            response.raise_for_status()
    except httpx.HTTPError as exc:
        logger.error(f"LLM request failed: {exc}")
        raise RuntimeError(f"LLM service unavailable: {exc}") from exc

    raw_text = response.json().get("response", "").strip()

    # Strip markdown code fences if the LLM wrapped the JSON
    if raw_text.startswith("```"):
        raw_text = raw_text.split("```")[1]
        if raw_text.startswith("json"):
            raw_text = raw_text[4:]
        raw_text = raw_text.strip()

    try:
        data = json.loads(raw_text)
        return AnalysisData(
            sentiment_summary=data["sentiment_summary"],
            top_insights=[Insight(**i) for i in data["top_insights"]],
            strategic_recommendation=data["strategic_recommendation"],
        )
    except (json.JSONDecodeError, KeyError, TypeError) as exc:
        logger.error(f"Failed to parse LLM response: {exc}\nRaw: {raw_text}")
        raise ValueError("LLM returned an unexpected response format") from exc
