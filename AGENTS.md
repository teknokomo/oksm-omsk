# AGENTS.md — OKSM-OMSK (`oksm-omsk`)

Омский репозиторий работы по стандарту **OKSM / ОКСМ** для метапроекта «Омск — столица мира»: профиль **OMSK-MEA** (`profiles/omsk/`) и эталонная реализация (`omsk-meta-core/`).

Универсальное ядро стандарта находится в отдельном репозитории [`teknokomo/oksm`](https://github.com/teknokomo/oksm) (локально `../oksm/`).

## Правила

1. **Не смешивать уровни:** омская специфика (Омск/Омская область, РФ-нормативы, 20 направлений, Киберплан, пилоты) — только здесь, в `profiles/omsk/` и `omsk-meta-core/`; универсальное ядро `../oksm/` остаётся territory-agnostic.
2. **Не выдумывать факты, владельцев, KPI, бюджеты, требования и нормативы.** Поля без утверждённого значения — `TBD`/`draft`/`verify`; у чисел — provenance (`source`, `standard_ref`, `catalog_ref`, `assumption`, `calculation`, `simulation`, `test`, `estimate_tbd`).
3. **ID-политика:** `canonical_id` формата `omsk:<kind>:<value>`; ISO/IEC 81346 + алиасы внешних систем; IFC GlobalId — только IFC-сущность; официальные ID (ЕГРН/КСИ) сохраняются.
4. **Тяжёлые BIM/CAD/ГИС/видео не коммитить в Git:** CDE/object storage + манифесты/хеши (DVC/lakeFS, Git LFS на старте).
5. **ПДн, секреты, коммерческая тайна** — не в открытом графе/репозитории; отдельный защищённый контур, RBAC.
6. **Изменения утверждённых элементов** — через ADR/change request и ревью; генерируемые сущности — `proposed` до утверждения.
7. **Проверки** (из корня `oksm-omsk`, при наличии `../oksm/`):
   ```bash
   python3 ../oksm/validators/validate.py profile profiles/omsk
   python3 ../oksm/validators/validate.py project omsk-meta-core --profile profiles/omsk
   python3 ../oksm/validators/validate.py all
   python3 -m unittest discover -s omsk-meta-core/tests -v
   python3 -m unittest discover -s tests -v
   ```
8. **Совместимость:** версии стандарта/профиля фиксируются в `omsk-meta-core/config/omsk-meta-core.config.json`; при обновлении стандарта — проверить совместимость и обновить ADR/CHANGELOG.
9. **Документация:** поддерживать `README.md` (English) и `README.ru.md` (русский) и ссылки на стандарт `oksm` и реализацию.
10. **Исследования не хранить в этом репозитории:** материалы глубоких исследований, транскрипты и сырые отчёты по умолчанию хранятся в локальном рабочем пространстве Universe Medio (`universo-medio/docs/research/`), а не в `oksm`/`oksm-omsk`. В этих репозиториях — только стандарт, профиль и реализация.
