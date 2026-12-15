# ComplimentsBot — база знаний

Бот по расписанию (по умолчанию 10:00 и 23:00) присылает получателю комплименты, предсказания и т.п. через Gemini.
Подробное описание функций — в `README.md`.

## Устройство
- `main.py` — хэндлеры, расписание (`scheduler`/`run_slot`), `on_error` (dp.errors). Панели `/admin` нет — ручные действия через `control.py`.
- `ai.py` — цепочка моделей Gemini (`discover_models`), при лимите берёт следующую; запасные тексты — `fallback.py` (или свои в `my_persona.py`).
- `persona.py` — загрузка профиля получателя: приватный `my_persona.py` → старый `girl_profile.py` → шаблон `persona_example.py`.
  Прозвища: `NICKNAMES` из env перекрывает профиль; пустой список — проверка прозвищ выключена.
- `admin_log.py` — журнал админа: пишет в лог записи `event: "journal"` (поле `text` — HTML), внешний админ-бот пересылает их владельцу без звука.
  Сам проверяет связь с Telegram раз в минуту (`network_down`/`_network_up`). Никогда не роняет бота.
- `control.py` — внутренний API на порту 8081 (наружу только `127.0.0.1:18081`), заголовок `X-Control-Token` = `CONTROL_TOKEN`.
  `/status`, `/send`, `/plan`, `/unplan`, `/pause`, `/schedule/add`, `/schedule/remove`. Пустой токен — API выключен.
- `storage.py` — JSON-хранилище (расписание, история без повторов, счётчики, `pending` — отложенные из-за сети).
- `config.py` — всё из env; пустые значения (Portainer) → по умолчанию. `RECIPIENT_NAME`/`BIRTHDAY` читают и старые `GIRL_NAME`/`GIRL_BIRTHDAY`.
- Доступ: только `ALLOWED_USERS` и `ADMIN_ID` (`access_guard`).
- Свой механизм сбоев сети: `postpone`/`deliver_when_online` раз в полчаса, переживает перезапуск; после восстановления шлёт `OFFLINE_NOTICE`.

## Деплой
- Docker Compose (Portainer stack), секреты в переменных окружения стека, данные в томе `compliment-data`.
- Python 3.13, зависимости строго из `requirements.lock`.

## Логи
- JSON (`logsetup.py`), bot=compliment-bot. Ошибки хэндлеров ловит `on_error`: лог + короткая выжимка админу.
- Строка запуска: `Бот запущен. Расписание: ...`.

## Известные ситуации
- «Ни одна модель не ответила: 402 RESOURCE_EXHAUSTED» на всех моделях — закончились предоплаченные кредиты Gemini API
  (prepay billing в AI Studio): уходит запасной текст, нужно пополнить баланс проекта.
- «429 RESOURCE_EXHAUSTED» в конце цепочки при сбое сети/DNS на сервере — это лишь последняя ошибка цепочки, не причина;
  после восстановления сети модели отвечают.
