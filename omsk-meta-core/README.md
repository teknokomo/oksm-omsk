# omsk-meta-core — реализация метапроекта «Омск — столица мира»

Статус: скелет v0.1.0 (27.12.2026). Реализация профиля **OMSK-MEA** стандарта **OKSM / ОКСМ** ([Omsk Kiberplan Standard for Metaprojects](https://github.com/teknokomo/oksm)) v0.1.0 в репозитории [`teknokomo/oksm-omsk`](https://github.com/teknokomo/oksm-omsk).

- Стандарт (универсальное ядро, отдельный репозиторий): [`OKSM / ОКСМ`](https://github.com/teknokomo/oksm) ([русский README](https://github.com/teknokomo/oksm/blob/main/README.ru.md); локально `../oksm/`)
- Профиль OMSK-MEA: [`profiles/omsk/`](../profiles/omsk/README.md) (в этом репозитории)
- Инженерный профиль мегамашин (рабочее пространство Universe Medio): [`docs/megamachine-engineering.md`](../../universo-medio/docs/megamachine-engineering.md)
- Исследования 26–27.12.2026 (вне репозитория): локальное рабочее пространство Universe Medio, [`docs/research/2026-12-27-metropolis-documentation-methodology/`](../../universo-medio/docs/research/2026-12-27-metropolis-documentation-methodology/README.md)

## Что уже есть

- `portfolio/directions.yaml` — **20 направлений реновации** (по презентации 3.0, разделы 3–22) с canonical ID, владельцами (пока `TBD`) и статусами `draft`.
- `portfolio/programmes.yaml` — реестр крупных проектов/мегапроектов (черновой, `draft`) со ссылками на направления.
- `registry/standards.yaml` — реестр стандартов и нормативов (международный + российский слой; непроверенные версии помечены `verify`).
- `registry/organisations.yaml` — минимальный реестр организаций (по открытым данным презентации/проекта).
- `ontology/omsk_core.yaml` — профиль онтологии (расширяет `oksm_core.yaml`, namespace `omsk`).
- `decisions/ADR-0001-initial-scope.md` — первоначальные решения по разделению стандарта/профиля/реализации и первому пилоту.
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
