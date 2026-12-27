🇬🇧 [English](README.md) | 🇷🇺 **Русский**

[![Version](https://img.shields.io/badge/version-0.1.0-blue)](omsk-meta-core/VERSION)
[![License: Omsk Open License](https://img.shields.io/badge/license-Omsk%20Open%20License-green)](LICENSE.md)

![Технокомо — 73-й Меридиан](docs/assets/teknokomo-om73-ru.jpg)

## Разработчики

Разработано [Вселенская Гвардия (Текнокомо)](https://universo.pro/). Автор Владимир Левадный.

Сделано при поддержке [Консорциума «73-й Меридиан»](https://om73.ru).

# ОКСМ-Омск — профиль OMSK-MEA и эталонная реализация

**OKSM-OMSK — OMSK-MEA profile and reference implementation**

Статус: **0.1.0 (draft)**.

В этом репозитории ведётся омская работа по стандарту **OKSM / ОКСМ** ([`teknokomo/oksm`](https://github.com/teknokomo/oksm)):

- **`profiles/omsk/`** — профиль **OMSK-MEA** стандарта OKSM: Омск и Омская область, 20 направлений реновации, российский нормативный слой, пилотные срезы, привязка к Киберплану/Universo Platformo.
- **`omsk-meta-core/`** — эталонная реализация метапроекта «Омск — столица мира» (скелет v0.1.0): 20 направлений, реестр программ, реестры стандартов/организаций, профиль онтологии, ADR.
- **`omsk-meta-core/experimental/eep-001-ieo/`** — запланированный ненормативный пилот экспериментального паттерна OKSM EEP-001 (Interpretation and Evidence Overlay / слой трактовок и доказательств) для OMSK-MEA; не входит в conformance профиля.

Универсальное, не зависящее от территории ядро стандарта живёт отдельно в [`teknokomo/oksm`](https://github.com/teknokomo/oksm). Правило: **омская специфика не попадает в универсальное ядро** — она находится здесь и ссылается на ядро.

## Структура репозитория

```text
oksm-omsk/
├── README.md, README.ru.md, AGENTS.md, CLAUDE.md, LICENSE.md, LICENSE-RU.md
├── docs/assets/             # баннеры README репозитория
├── profiles/omsk/           # профиль OMSK-MEA (profile.yaml, README, compliance-ru.md)
└── omsk-meta-core/          # эталонная реализация (портфель, реестры, онтология, ADR, тесты, план экспериментального пилота)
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
- Запланированный экспериментальный пилот EEP-001 (ненормативно): [`omsk-meta-core/experimental/eep-001-ieo/README.md`](omsk-meta-core/experimental/eep-001-ieo/README.md)
- Инструкции для агентов: [`AGENTS.md`](AGENTS.md) / [`CLAUDE.md`](CLAUDE.md)
- Лицензия: [`LICENSE.md`](LICENSE.md) (English) / [`LICENSE-RU.md`](LICENSE-RU.md) (русский)
- English README: [`README.md`](README.md)
