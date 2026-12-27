# omsk-meta-core — реализация метапроекта «Омск — столица мира»

Статус: скелет v0.1.0 (27.12.2026). Реализация профиля **OMSK-MEA** стандарта **OKSM / ОКСМ** ([Omsk Kiberplan Standard for Metaprojects](https://github.com/teknokomo/oksm)) v0.1.0 в репозитории [`teknokomo/oksm-omsk`](https://github.com/teknokomo/oksm-omsk).

- Стандарт (универсальное ядро, отдельный репозиторий): [`OKSM / ОКСМ`](https://github.com/teknokomo/oksm) ([русский README](https://github.com/teknokomo/oksm/blob/main/README.ru.md))
- Профиль OMSK-MEA: [`profiles/omsk/`](../profiles/omsk/README.md) (в этом репозитории)
- Инженерный профиль мегамашин публикуется отдельно.

## Что уже есть

- `portfolio/directions.yaml` — **20 направлений реновации** (по презентации 3.0, разделы 3–22) с canonical ID, владельцами (пока `TBD`) и статусами `draft`.
- `portfolio/programmes.yaml` — реестр крупных проектов/мегапроектов (черновой, `draft`) со ссылками на направления.
- `registry/standards.yaml` — реестр стандартов и нормативов (международный + российский слой; непроверенные версии помечены `verify`).
- `registry/organisations.yaml` — минимальный реестр организаций (по открытым данным презентации/проекта).
- `ontology/omsk_core.yaml` — профиль онтологии (расширяет `oksm_core.yaml`, namespace `omsk`).
- `decisions/ADR-0001-initial-scope.md` — первоначальные решения по разделению стандарта/профиля/реализации и первому пилоту.
- `decisions/ADR-0002-experimental-ieo-pilot.md` — решение запланировать 90-дневный пилот экспериментального паттерна OKSM EEP-001 (слой трактовок и доказательств) без изменения conformance.
- `experimental/eep-001-ieo/README.md` — план пилота EEP-001: домен, шаблоны M1–M3, роли, этапы 90 дней, метрики и стоп-сигналы; статус `planned`, в conformance не входит.
- Пустые контуры под требования (`requirements/`), архитектуру (`architecture/`), CI (`ci/`), инструменты (`tools/`), генерируемые артефакты (`generated/`) и доменные репозитории (`domains/`) — с README/правилами.

## Чего пока нет (следующие шаги)

- Утверждённых владельцев направлений, KPI/бюджетов/сроков (нужно согласовать с пользователем).
- Реальных требований StrictDoc L0–L2, моделей ArchiMate/SysML v2 SoS, ГИС-слоёв и IFC/STEP-артефактов.
- Доменных репозиториев `omsk-sea-hydro`, `omsk-terrapolis`, `omsk-energy-transport`, `omsk-megamachine`, `omsk-cyberplan` (пока только план в `domains/README.md`).
- Интеграции с Universo Platformo / Киберпланом (контракт обмена — на этапе 61–90 дней пилота).

## Команды

```bash
# из корня репозитория oksm-omsk (рядом должен быть развёрнут ../oksm)
python3 ../oksm/validators/validate.py profile profiles/omsk
python3 ../oksm/validators/validate.py project omsk-meta-core --profile profiles/omsk
python3 ../oksm/validators/validate.py all
python3 -m unittest discover -s omsk-meta-core/tests -v
```

## Правила

См. [`AGENTS.md`](AGENTS.md), [`AGENTS.md` репозитория oksm-omsk](../AGENTS.md) и [`AGENTS.md` стандарта OKSM](https://github.com/teknokomo/oksm/blob/main/AGENTS.md). Реальные данные и владельцы не выдумываются: поля, требующие решения пользователя/экспертов, помечены `TBD`/`draft`; у чисел — provenance.
