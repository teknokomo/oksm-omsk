# AGENTS.md — `omsk-meta-core` (реализация OMSK-MEA)

Репозиторий/каталог реализации метапроекта «Омск — столица мира» по универсальному стандарту **OKSM / ОКСМ** (отдельный репозиторий [`teknokomo/oksm`](https://github.com/teknokomo/oksm), локально `../oksm/`) и профилю OMSK-MEA (`../profiles/omsk/` в репозитории `oksm-omsk`).

## Правила

1. Следовать стандарту OKSM / ОКСМ (версия из `config/omsk-meta-core.config.json`) и профилю OMSK-MEA; специфика Омска/РФ — здесь и в профиле, не в универсальном ядре.
2. **Не выдумывать факты, владельцев, KPI, бюджеты, требования и нормативы.** Поля без утверждённого значения — `TBD`/`draft`/`verify`; у чисел — provenance (`source`, `standard_ref`, `catalog_ref`, `assumption`, `calculation`, `simulation`, `test`, `estimate_tbd`).
3. ID-политика: `canonical_id` формата `omsk:<kind>:<value>`; ISO/IEC 81346 + алиасы внешних систем; IFC GlobalId — только IFC-сущность; официальные ID (ЕГРН/КСИ) сохраняются.
4. Тяжёлые BIM/CAD/ГИС/видео не коммитить в Git: CDE/object storage + манифесты/хеши (DVC/lakeFS, Git LFS на старте).
5. ПДн, секреты, коммерческая тайна — не в открытом графе/репозитории; отдельный защищённый контур, RBAC.
6. Любое изменение утверждённых элементов — через ADR/change request и ревью; генерируемые сущности — `proposed` до утверждения.
7. Проверки перед коммитом (из корня `oksm-omsk`, при наличии `../oksm`): `python3 ../oksm/validators/validate.py project omsk-meta-core --profile profiles/omsk`, `python3 -m unittest discover -s omsk-meta-core/tests -v`, тесты `oksm-omsk`.
8. Доменные репозитории (`omsk-sea-hydro`, `omsk-terrapolis`, `omsk-energy-transport`, `omsk-megamachine`, `omsk-cyberplan`) подключаются по мере готовности; границы владения и контракты обмена фиксируются в ADR/реестрах.
9. Публикация материалов метапроекта — через `omsk-konsensus` и только после согласования пользователем; секреты/токены не печатать и не коммитить.
