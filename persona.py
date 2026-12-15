"""Профиль получателя: приватный `my_persona.py` (не в git) → устаревший `girl_profile.py` → шаблон."""
import os

try:
    import my_persona as _p
except ImportError:
    try:
        import girl_profile as _p  # старое имя приватного файла
    except ImportError:
        import persona_example as _p

import fallback as _fallback

PROFILE: str = getattr(_p, "PROFILE", None) or getattr(_p, "GIRL_PROFILE", "")
THEMES: dict[str, list[str]] = _p.THEMES
FORMATS: list[str] = _p.FORMATS
MOODS: dict[str, str] = _p.MOODS
SUPERPOWERS_HINT: str = _p.SUPERPOWERS_HINT

_env_nicks = [n.strip() for n in os.getenv("NICKNAMES", "").split(",") if n.strip()]
NICKNAMES: list[str] = _env_nicks or list(getattr(_p, "NICKNAMES", []))

OFFLINE_NOTICE: str = (os.getenv("OFFLINE_NOTICE", "").strip() or getattr(_p, "OFFLINE_NOTICE", "")
                       or "📡 Связь с сервером ненадолго пропадала, но сообщение доехало — держи ❤️")

# Запасные тексты: из профиля, если он их задаёт, иначе нейтральные из fallback.py.
COMPLIMENTS = getattr(_p, "COMPLIMENTS", _fallback.COMPLIMENTS)
PREDICTIONS = getattr(_p, "PREDICTIONS", _fallback.PREDICTIONS)
COOKIES = getattr(_p, "COOKIES", _fallback.COOKIES)
SECRETS = getattr(_p, "SECRETS", _fallback.SECRETS)
SUPERPOWERS = getattr(_p, "SUPERPOWERS", _fallback.SUPERPOWERS)
RIDDLES = getattr(_p, "RIDDLES", _fallback.RIDDLES)
GOOD_NIGHTS = getattr(_p, "GOOD_NIGHTS", _fallback.GOOD_NIGHTS)
SUPPORT = getattr(_p, "SUPPORT", _fallback.SUPPORT)
