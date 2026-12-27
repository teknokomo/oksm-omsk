# ОКСМ-Омск — профиль OMSK-MEA и эталонная реализация

**OKSM-OMSK — OMSK-MEA profile and reference implementation**

Статус: **0.1.0 (draft, 27.12.2026)**.

В этом репозитории ведётся омская работа по стандарту **OKSM / ОКСМ** ([`teknokomo/oksm`](https://github.com/teknokomo/oksm)):

- **`profiles/omsk/`** — профиль **OMSK-MEA** стандарта OKSM: Омск и Омская область, 20 направлений реновации, российский нормативный слой, пилотные срезы, привязка к Киберплану/Universo Platformo.
- **`omsk-meta-core/`** — эталонная реализация метапроекта «Омск — столица мира» (скелет v0.1.0): 20 направлений, реестр программ, реестры стандартов/организаций, профиль онтологии, ADR.
- **`research/2026-12-27-metropolis-documentation-methodology/`** — глубокие исследования Gemini/ChatGPT, синтез и источники, ставшие основанием OKSM и OMSK-MEA.
- **`research/2026-12-27-suzdal-interpretation-network/`** — корпус, транскрипты видео, описательная база концепций «Трактовочной сети Суздаль» и синтез глубоких исследований Gemini/ChatGPT о возможном слое интерпретаций для OMSK-MEA (без изменения ядра OKSM).

Универсальное, не зависящее от территории ядро стандарта живёт отдельно в [`teknokomo/oksm`](https://github.com/teknokomo/oksm) (локально рядом: `../oksm/`). Правило: **омская специфика не попадает в универсальное ядро** — она находится здесь и ссылается на ядро.

## Структура репозитория

```text
oksm-omsk/
├── README.md, README.ru.md, AGENTS.md
├── profiles/omsk/           # профиль OMSK-MEA (profile.yaml, README, compliance-ru.md)
├── omsk-meta-core/          # эталонная реализация (портфель, реестры, онтология, ADR, тесты)
└── research/                # глубокие исследования и синтез (27.12.2026)
```

## Быстрый старт

Репозиторий стандарта `oksm` должен быть развёрнут рядом (`../oksm/`).

```bash
# проверить профиль OMSK-MEA по стандарту OKSM
python3 ../oksm/validators/validate.py profile profiles/omsk

# проверить эталонную реализацию по OKSM + OMSK-MEA
python3 ../oksm/validators/validate.py project omsk-meta-core --profile profiles/omsk

# проверить сам OKSM и доступные ему профили
python3 ../oksm/validators/validate.py all

# тесты
python3 -m unittest discover -s omsk-meta-core/tests -v
python3 -m unittest discover -s tests -v
```

## Связанные документы

- Стандарт OKSM (универсальное ядро): [`teknokomo/oksm`](https://github.com/teknokomo/oksm) — [`README.ru.md`](https://github.com/teknokomo/oksm/blob/main/README.ru.md) / [`README.md`](https://github.com/teknokomo/oksm/blob/main/README.md)
- Профиль OMSK-MEA: [`profiles/omsk/README.md`](profiles/omsk/README.md)
- Эталонная реализация: [`omsk-meta-core/README.md`](omsk-meta-core/README.md)
- Исследования-основание: [`research/2026-12-27-metropolis-documentation-methodology/README.md`](research/2026-12-27-metropolis-documentation-methodology/README.md)
- Исследование «Трактовочной сети Суздаль» и слоя интерпретаций для OMSK-MEA: [`research/2026-12-27-suzdal-interpretation-network/README.md`](research/2026-12-27-suzdal-interpretation-network/README.md)
- Правила для агентов в репозитории: [`AGENTS.md`](AGENTS.md)
- English README: [`README.md`](README.md)
