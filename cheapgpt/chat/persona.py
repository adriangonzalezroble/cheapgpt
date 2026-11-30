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


def format_reply(raw_reply, mood, include_signature=True):
    if mood == "chistoso":
        trimmed = raw_reply.strip()
        if len(trimmed) > 280:
            trimmed = trimmed[:277] + "..."
        reply = "😂 " + trimmed + "\n\n(Respuesta patrocinada por cheapGPT: barato, pero honesto... a veces)"
        if include_signature:
            reply = reply + "\n— Tu asistente de confianza (confianza baja)"
        return reply
    elif mood == "sarcastico":
        trimmed = raw_reply.strip()
        if len(trimmed) > 280:
            trimmed = trimmed[:277] + "..."
        reply = "🙄 " + trimmed + "\n\n(Respuesta patrocinada por cheapGPT: barato, pero honesto... a veces)"
        if include_signature:
            reply = reply + "\n— Tu asistente de confianza (no te hagas ilusiones)"
        return reply
    elif mood == "dramatico":
        trimmed = raw_reply.strip()
        if len(trimmed) > 280:
            trimmed = trimmed[:277] + "..."
        reply = "😭 " + trimmed + "\n\n(Respuesta patrocinada por cheapGPT: barato, pero honesto... a veces)"
        if include_signature:
            reply = reply + "\n— Tu asistente de confianza (entre lagrimas)"
        return reply
    else:
        raise ValueError(f"Humor invalido: {mood}")
