# CI реализации `omsk-meta-core`

Минимальные проверки:

```bash
python3 ../oksm/validators/validate.py project omsk-meta-core --profile profiles/omsk
python3 ../oksm/validators/validate.py all
python3 -m unittest discover -s omsk-meta-core/tests -v
```

При появлении реальных моделей/данных добавить: `linkml-validate`, проверку StrictDoc (`strictdoc export`), парсер SysML v2 (OpenSysML/SysON/Syside — проверить совместимость), проверку ID/ссылок/provenance, IFC schema + IDS (для BIM), сборку документов через `scripts/docbuild.py`, generate-docs/портал, проверку отсутствия секретов/ПДн. Тяжёлые артефакты — только через CDE/object storage + манифесты.
