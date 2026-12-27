# AGENTS.md — `omsk-meta-core` (реализация OMSK-MEA)

Каталог реализации метапроекта «Омск — столица мира» по универсальному стандарту **OKSM / ОКСМ** (отдельный репозиторий [`teknokomo/oksm`](https://github.com/teknokomo/oksm)) и профилю OMSK-MEA (`profiles/omsk/`).

## Перед изменениями

- Прочитать корневой `AGENTS.md`, этот файл, `README.md` и профильные документы; проверить `git status` и `git diff`, сохранить посторонние изменения пользователя.
- Соблюдать общий стандарт оформления README и агентских файлов (skill `repository-standards`), включая правило английских сообщений коммитов.

## Правила

1. Следовать стандарту OKSM / ОКСМ (версия из `config/omsk-meta-core.config.json`) и профилю OMSK-MEA; специфика Омска/РФ — здесь и в профиле, не в универсальном ядре.
2. **Не выдумывать факты, владельцев, KPI, бюджеты, требования и нормативы.** Поля без утверждённого значения — `TBD`/`draft`/`verify`; у чисел — provenance (`source`, `standard_ref`, `catalog_ref`, `assumption`, `calculation`, `simulation`, `test`, `estimate_tbd`).
3. ID-политика: `canonical_id` формата `omsk:<kind>:<value>`; ISO/IEC 81346 + алиасы внешних систем; IFC GlobalId — только IFC-сущность; официальные ID (ЕГРН/КСИ) сохраняются.
4. Тяжёлые BIM/CAD/ГИС/видео не коммитить в Git: CDE/object storage + манифесты/хеши (DVC/lakeFS, Git LFS на старте).
5. ПДн, секреты, коммерческая тайна — не в открытом графе/репозитории; отдельный защищённый контур, RBAC.
6. Любое изменение утверждённых элементов — через ADR/change request и ревью; генерируемые сущности — `proposed` до утверждения.
7. Экспериментальные расширения (EEP-001 и последующие) хранятся в `experimental/`, не входят в conformance и не изменяют SoT-реестры без ADR/Change Request.
8. Никакой «внутренней кухни»: не включать локальные пути, сведения о рабочих пространствах, черновиках, исследовательских пайплайнах и чатах ИИ в файлы репозитория.
9. Язык коммитов — английский; коммиты и пуши в GitHub — только по явному запросу/согласованию пользователя.
10. Доменные репозитории (`omsk-sea-hydro`, `omsk-terrapolis`, `omsk-energy-transport`, `omsk-megamachine`, `omsk-cyberplan`) подключаются по мере готовности; границы владения и контракты обмена фиксируются в ADR/реестрах.
11. Публикация материалов метапроекта — через `omsk-konsensus` и только после согласования пользователем; секреты/токены не печатать и не коммитить.

## Проверки

Из корня `oksm-omsk` (при наличии соседнего checkout `../oksm`):

```bash
python3 ../oksm/validators/validate.py project omsk-meta-core --profile profiles/omsk
python3 -m unittest discover -s omsk-meta-core/tests -v
python3 -m unittest discover -s tests -v
```
