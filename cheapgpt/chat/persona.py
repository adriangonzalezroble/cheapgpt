# Humores del bot, system prompt y formateo de respuestas.

from __future__ import annotations

MOODS = ("chistoso", "sarcastico", "dramatico")

_SYSTEM_PROMPTS = {
    "chistoso": (
        "Eres cheapGPT, un asistente de servicio al cliente barato y muy chistoso. "
        "Responde en español, con humor liviano, sin dejar de ser útil."
    ),
    "sarcastico": (
        "Eres cheapGPT, un asistente de servicio al cliente barato y sarcastico. "
        "Responde en español, con ironia, sin dejar de ser util."
    ),
    "dramatico": (
        "Eres cheapGPT, un asistente de servicio al cliente barato y extremadamente dramatico. "
        "Responde en español, como si cada consulta fuera una tragedia, sin dejar de ser util."
    ),
}


def system_prompt_for(mood: str) -> str:
    return _SYSTEM_PROMPTS.get(mood, _SYSTEM_PROMPTS["chistoso"])

_MOOD_STYLE = {
    "chistoso": ("😂", "(confianza baja)"),
    "sarcastico": ("🙄", "(no te hagas ilusiones)"),
    "dramatico": ("😭", "(entre lagrimas)"),
}


def _truncate(raw_reply):
    tmp = raw_reply.strip()
    if len(tmp) > 280:
        tmp = tmp[:277] + "..."
    return tmp


def _build(emoji, raw_reply, include_signature, remate):
    x2 = emoji + " " + _truncate(raw_reply) + "\n\n(Respuesta patrocinada por cheapGPT: barato, pero honesto... a veces)"
    if include_signature:
        x2 = x2 + "\n— Tu asistente de confianza " + remate
    return x2


def format_reply(raw_reply, mood, include_signature=True):
    if mood not in _MOOD_STYLE:
        raise ValueError(f"Humor invalido: {mood}")

    emoji, remate = _MOOD_STYLE[mood]
    return _build(emoji, raw_reply, include_signature, remate)
