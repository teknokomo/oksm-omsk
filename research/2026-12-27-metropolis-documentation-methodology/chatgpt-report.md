# Методология профессионального описания мегаполиса и метапроекта «Омск — столица мира»

## Выводы исследования и рекомендуемая архитектура

**Ключевой вывод:** единой зрелой методологии, которая в одной нотации профессионально описывает одновременно стратегию региона, территорию, организации, общество, экономику, транспорт, инженерные сети, здания, промышленные установки, машины, детали, процессы, требования, бюджеты и их жизненный цикл, **не существует**. Международные стандарты специально разделяют эти области. ISO/IEC/IEEE 15288 задаёт процессы жизненного цикла систем, но прямо не предписывает метод моделирования; ISO 371xx описывает управление устойчивыми и «умными» городами; ArchiMate — архитектуру организаций и мотивацию; SysML v2 — инженерную архитектуру сложных систем; BIM/IFC — построенные активы; GIS/CityGML/LandInfra — территорию и инфраструктуру; IEC CIM — энергосистему; LADM — землю и права; отраслевые транспортные стандарты — общественный транспорт; RDF/OWL/SHACL и графы — семантическую интеграцию. [[1]](https://www.iso.org/standard/81702.html)

Следовательно, для «Омска — столицы мира» правильная конструкция — не «найти универсальный язык города», а создать **федеративную Model-Based Metropolitan Engineering Architecture**, условно **OMSK-MEA**, поверх существующих стандартов. Её ядром должны стать: ISO/IEC/IEEE 15288 + SoS для жизненного цикла; ISO 37101/37104/37106 для уровня города; ArchiMate для стратегии, capabilities, организаций и программ; SysML v2/KerML для инженерных систем систем; ISO 19650 + IFC 4.3 + GIS для построенной среды; LinkML/RDF/SHACL и граф знаний для общей семантики; единая идентификация и цифровая нить, а не одна гигантская модель. Именно федеративный подход соответствует современной логике National Digital Twin: британская программа определяет национальный двойник как экосистему взаимодействующих двойников и делает акцент на открытых, переиспользуемых компонентах, совместном использовании данных и измеримой ценности. [[2]](https://www.gov.uk/government/publications/what-a-digital-twin-is-and-how-you-can-contribute/national-digital-twin-programme-ndtp-principles)

Для вашего случая я рекомендую следующий **основной стек**:

| Слой | Основное решение | Резерв / дополнение | Почему |
| --- | --- | --- | --- |
| Стратегия мегапроекта | ArchiMate 3.2 + Archi | UAF / TOGAF | ArchiMate хорошо связывает motivation → capability → organization → application/technology → implementation; Archi — актуальный OSS-инструмент с поддержкой 3.2. [[3]](https://help.opengroup.org/hc/en-us/articles/32115890396562-ArchiMate-Certification-Exam-Q-As) |
| SoS / инженерная архитектура | SysML v2 + KerML + SysON | Arcadia/Capella | SysML v2 формализован OMG; SysON к концу 2026 имеет актуальную ветку 2026.9.0 и открытую SysML v2-среду. Arcadia/Capella зрелее как инженерная методика, но имеет собственный метамодельный мир. [[4]](https://www.omg.org/spec/SysML) |
| Требования | StrictDoc | Sphinx-Needs / Doorstop | Git-native plain-text, трассировка и экспорт; StrictDoc в 2026 активно развивается. [[5]](https://strictdoc-project.github.io/) |
| Онтология / каноническая схема | LinkML + RDF/JSON-LD + SHACL | OWL 2 + Protégé/Jena | LinkML удобен как YAML-first схема и умеет генерировать JSON/RDF; SHACL — формальный валидатор RDF. [[6]](https://github.com/linkml/linkml) |
| Граф интеграции | LadybugDB для локального/embedded графа; RDF store для семантики | Neo4j CE | Ladybug — активно поддерживаемый преемник Kuzu после архивирования Kuzu в 2025; Neo4j CE GPLv3, поэтому лицензию нужно учитывать. [[7]](https://github.com/LadybugDB/ladybug/blob/main/README.md) |
| BIM | IFC 4.3 / ISO 16739-1:2024 + IfcOpenShell/Bonsai | коммерческие BIM authoring tools как внешние клиенты | IFC 4.3 официально опубликован как ISO 16739-1:2024; IfcOpenShell 0.9 к концу 2026 предоставляет Python/C++/CLI и Bonsai. [[8]](https://www.buildingsmart.org/standards/bsi-standards/industry-foundation--classes/) |
| GIS | PostGIS + QGIS + GeoServer | отдельное spatial lakehouse | На 26 декабря 2026 QGIS 4.4.0, PostGIS 3.7.1 и GeoServer 3.0.3 являются актуальными опубликованными версиями. [[9]](https://qgis.org/download/?trk=public_post_comment-text) |
| Web-3D | CesiumJS + 3D Tiles/glTF | Three.js / Unreal | 3D Tiles 1.1 — стандарт OGC для потокового масштабного 3D; CesiumJS — Apache-2.0. [[10]](https://docs.ogc.org/cs/22-025r4/22-025r4.html?swpmtx=78415a4ea7d36d033d0c2f7826be6fe6&swpmtxnonce=6b73bd11f3) |
| Симуляции | FMI 3.0 + SSP 2.0 + OpenModelica | специализированные отраслевые симуляторы | FMI задаёт интерфейс моделей, SSP — композицию и параметризацию систем моделей. [[11]](https://fmi-standard.org/docs/3.0/) |
| Промышленная цифровая нить | STEP AP242 + AAS / IEC 63278 | PLM конкретных производств | AAS стандартизирует цифровое представление промышленных активов на всём жизненном цикле. [[12]](https://webstore.iec.ch/en/publication/65628?trk=public_post_comment-text) |
| Документация | MkDocs/Quarto/Typst + Mermaid/D2/PlantUML | Sphinx | HTML/PDF — производные артефакты; source of truth остаётся машинно-проверяемым текстом и моделями. |
| Интеграция | Python + TypeScript + Git + CI + object storage | event bus/API gateway при эксплуатации | Интеграция через стабильные ID, открытые форматы и generated views, а не через копирование сущностей между системами. |

Это должно работать как **«граф цифровой нити»**, где никакая база не пытается заменить специализированные модели. IFC остаётся источником геометрии и данных здания, GIS — пространственной истины, STEP — изделия, SysML — архитектуры и интерфейсов, ERP/PLM — производственных и эксплуатационных транзакций, а граф хранит **идентичность и отношения между ними**.

**Статус исследования.** Сайт `omskmir.ru` не удалось получить через исследовательский веб-интерфейс, а поисковые системы не вернули индексированную презентацию 3.0; поэтому структура направлений и проектов в настоящем отчёте принимается из предоставленного вами описания, а не представляется как независимо проверенная версия сайта. Запрос датирован 27 декабря 2026 года; техническая дата сессии — 26 декабря 2026 года по Europe/Oslo, поэтому я не приписываю исследованию сведения, появившиеся после доступного момента 26 декабря. Для стандартов и инструментов использованы доступные к этому моменту первичные страницы ISO, IEC, OMG, OGC, buildingSMART, W3C, Eclipse, официальные репозитории и органы власти.

## Что действительно покрывают существующие методологии

### Системная инженерия, SoS и enterprise architecture

ISO/IEC/IEEE 15288:2023 — правильный **процессный фундамент**, но не язык описания мегаполиса. Стандарт охватывает полный жизненный цикл созданных человеком систем, допускает рекурсивное применение к системам и их элементам и прямо распространяется на systems of systems, однако не задаёт конкретной методологии, нотации или техники моделирования. Это принципиально: 15288 отвечает на вопрос «какие инженерные процессы должны существовать», но не «в какой одной модели нарисовать Омск». [[13]](https://www.iso.org/standard/81702.html)

ISO/IEC/IEEE 21839:2019 добавляет SoS-соображения к стадиям жизненного цикла, а ISO/IEC/IEEE 21841:2019 — нормализованную таксономию SoS. При этом 21839 также прямо не детализирует метод и процедуры. Для региона они полезны потому, что энергетика, транспорт, водоснабжение, здравоохранение, органы управления и производства являются операционно и организационно самостоятельными constituent systems, которые эволюционируют независимо. ISO 21841 на конец 2026 опубликован, но находится в процессе пересмотра, что необходимо зафиксировать в реестре стандартов. [[14]](https://webstore.iec.ch/en/publication/65570)

**SysML v2/KerML** — наиболее перспективный формальный язык верхне- и среднеуровневой инженерной модели. OMG публикует SysML 2.0 вместе с машинно-читаемыми артефактами и JSON-схемой; официальный репозиторий содержит текстовые модели, требования, allocation, verification и BNF грамматики. Поэтому SysML v2 значительно лучше подходит для docs/model-as-code, чем SysML v1, но он не заменяет GIS, IFC, экономическую модель, BPMN или правовой реестр. [[15]](https://www.omg.org/spec/SysML)

**UAF** полезен там, где требуется очень строгая многоаспектная архитектура предприятия/SoS: strategic, operational, resources, services, personnel, security, projects и standards. OMG UAF 1.2 остаётся официальной спецификацией. Для всех ~20 направлений применение UAF целиком, скорее всего, будет избыточно; оправдано либо урезанное профильное использование, либо применение его идей для governance и системы представлений. [[16]](https://www.omg.org/spec/UAF/1.2/About-UAF/)

**ArchiMate 3.2** — более практичный язык L0–L2: stakeholder, driver, goal, outcome, capability, business role, business process, application/service, technology, implementation и work package. Он не рассчитан на деталь машины, трубопровода или армирования, зато отлично заполняет разрыв «стратегия → возможности → организации → программы → ИТ». Архитектурный процесс можно брать из TOGAF 10th Edition, не принимая TOGAF как метамодель всего мегаполиса. [[17]](https://help.opengroup.org/hc/en-us/articles/32115890396562-ArchiMate-Certification-Exam-Q-As)

**Arcadia/Capella** — сильный резерв для архитектуры конкретных сложных систем. Arcadia поддерживает рекурсивную декомпозицию от operational analysis до physical architecture и специально допускает адаптацию к доменам. Capella остаётся промышленно применяемой open-source MBSE средой. Для всего мегапроекта я бы не делал Capella единым master-model: удобнее применять её внутри отдельных сложных инженерных программ, если команды предпочитают Arcadia SysML v2. [[18]](https://mbse-capella.org/arcadia?trk=article-ssr-frontend-pulse_little-text-block)

OPM, IDEF0 и GRAI/GIM полезны как **специализированные способы анализа процессов, функций и производственных организаций**, но не должны становиться каркасом всей информационной архитектуры. DoDAF и NAF — мощные архитектурные frameworks для оборонных и государственных систем; их представления интересны как reference architecture, но полный adoption для гражданского метапроекта породит значительную административную нагрузку. Zachman полезен как классификационная матрица вопросов «что/как/где/кто/когда/почему», но не является исполняемой методикой моделирования.

Итого по этому слою:

| Подход | Лучший уровень применения | Не покрывает |
| --- | --- | --- |
| ISO 15288 + 21839/21841 | lifecycle и governance всей SoS | форму модели и конкретные предметные данные [[19]](https://www.iso.org/standard/81702.html) |
| ArchiMate | миссия → capabilities → организации → программы | геометрию и инженерную детализацию [[20]](https://help.opengroup.org/hc/en-us/articles/32115890396562-ArchiMate-Certification-Exam-Q-As) |
| SysML v2 | SoS, требования, функции, интерфейсы, архитектуру | полноценный GIS/BIM/экономику/право [[21]](https://www.omg.org/spec/SysML) |
| UAF | многоаспектная архитектура крупнейших систем | высокая сложность внедрения [[16]](https://www.omg.org/spec/UAF/1.2/About-UAF/) |
| Arcadia/Capella | сложные инженерные подсистемы | городской кадастр, BIM и городские институты [[22]](https://mbse-capella.org/arcadia?trk=article-ssr-frontend-pulse_little-text-block) |
| TOGAF | процесс enterprise architecture | инженерную модель физического объекта [[23]](https://help.opengroup.org/hc/en-us/articles/32726995273362-Understanding-the-TOGAF-Standard) |

### Город, территория, BIM и инфраструктура

ISO 371xx — наиболее близкая к «методологии города» серия, но это **не инженерная метамодель города**. ISO 37104:2019 описывает практическое внедрение ISO 37101 и связывает стратегию города с programmes, projects, plans и services; ISO 37106:2021 задаёт citizen-centric и digitally-enabled operating model; ISO 37120/37122/37123 формируют показатели городских услуг, smart-city и resilience, а ISO 37124:2024 объясняет совместное применение этих индикаторов. ISO 37153:2024 оценивает зрелость и интероперабельность инфраструктур — энергетики, воды, транспорта, отходов и ICT — на разных стадиях жизненного цикла. Это хороший **L0/L1 governance layer**, но не язык деталей объектов. [[24]](https://www.iso.org/standard/70428.html)

ISO/IEC 30146:2019 — именно **ICT indicators** smart city, а не универсальная архитектура города; стандарт был подтверждён ISO в 2025 году. Его стоит использовать как один из KPI-наборов цифровизации, но не как основу КиберГосплана. [[25]](https://www.iso.org/standard/70302.html)

**CityGML 3.0** описывает семантическую 3D-модель города, поддерживает здания, транспорт, растительность, terrain, indoor representations, уровни детализации, динамические данные и domain extensions. OGC прямо позиционирует его для smart city, urban digital twins, planning, BIM integration, traffic, environment и simulation. Но CityGML не является PLM для экскаватора, ERP промышленного комплекса или моделью социального взаимодействия. [[26]](https://www.ogc.org/standards/citygml/)

**LandInfra/InfraGML** закрывает land/civil infrastructure: facilities, projects, alignments, roads, railways, surveying и land division; OGC также указывает wet infrastructure как область концептуальной модели. Его место — межсистемный слой линейной инфраструктуры, где IFC Infrastructure и GIS пересекаются. [[27]](https://www.ogc.org/standards/infragml/)

**BIM:** ISO 19650 задаёт management of information, а не геометрию. Части 1–4 охватывают concepts/principles, delivery, operation и information exchange. Для «Омска» это модель CDE и ответственности за информацию. IFC 4.3, официально ISO 16739-1:2024, должен стать vendor-neutral форматом built assets и инфраструктуры. При этом buildingSMART подчёркивает, что поддержка IFC инструментами часто ограничивается конкретными версиями и Model View Definitions: запись «мы используем IFC» сама по себе недостаточна. [[28]](https://committee.iso.org/sectors/building-construction/building-information-modelling)

ISO 29481-1:2025 особенно важен для вашего docs-as-code подхода: IDM описывает use case, business context и **exchange requirements**, то есть позволяет формализовать «кто, когда, кому и какую информацию обязан передать». Для CI это можно соединить с buildingSMART IDS 1.0, официальным стандартом с июня 2024 года, предназначенным для машинной проверки требований к IFC. Не следует путать **IDS** с **IFD**: IDS — specification требований к IFC-данным; IFD/data dictionary концептуально связан с ISO 12006-3, который описывает framework для object-oriented information dictionaries. [[29]](https://www.iso.org/standard/88515.html)

BCF должен использоваться как issue/coordination layer между BIM-инструментами: он ссылается на IFC GUID объектов и передаёт темы, viewpoints и замечания, не копируя саму BIM-модель. [[30]](https://technical.buildingsmart.org/standards/bcf//)

Вместо старого расплывчатого «LOD» для договорных информационных требований правильнее ориентироваться на **ISO 7817-1:2024 Level of Information Need**, который разделяет необходимый объём информации и применим ко всему жизненному циклу built asset. [[31]](https://www.iso.org/standard/82914.html)

Для земли и прав — **ISO 19152-1:2024 LADM**. Для карты и оперативных пространственных данных — PostGIS/GeoPackage и OGC API/сервисы. OGC GeoPackage 1.4 хранит vector, raster/tile и таблицы в SQLite; классический WFS по-прежнему валиден, но OGC уже рекомендует новый OGC API – Features как современную альтернативу. [[32]](https://www.iso.org/standard/81263.html)

Для электроэнергетики **IEC CIM** из серии IEC 61970/61968 должен быть отдельной предметной моделью: IEC 61970-301 определяет общую семантику объектов энергосистемы для интеграции приложений. Нельзя пытаться заменить CIM IFC или универсальной городской онтологией. [[33]](https://webstore.iec.ch/en/publication/74467)

Для общественного транспорта Transmodel EN 12896 является европейской reference data model, NeTEx — форматом network/timetable exchange, SIRI — оперативных сообщений; GTFS остаётся практичным публичным форматом расписаний и GTFS-Realtime — live arrivals, alerts и positions. В 2026 опубликована новая редакция CEN/TS 16614-1:2026, связанная с обновлением NeTEx. [[34]](https://transmodel-cen.eu/index.php/about/)

### Семантический слой и цифровая нить

Для метапроекта главным интеграционным механизмом должен быть **канонический понятийный слой**, но не «онтология, в которую насильно импортируется всё». LinkML хорошо подходит для authoring: схемы пишутся в YAML и генерируются в JSON/RDF и другие формы; RDF/OWL — для формальной семантики; SHACL — для проверки ограничений RDF; JSON-LD — для веб-обмена Linked Data. [[35]](https://github.com/linkml/linkml)

ISO 12006-3:2022 полезен для строительных словарей и cross-references между classifications, information models, object models, templates и process models. ISO 15926 полезен прежде всего для process plant и industrial facilities; новая часть ISO 15926-100:2026 подтверждает, что серия ориентирована на интеграцию life-cycle information process plants и требует harmonisation инженерных данных. Применять ISO 15926 ко всему городу не следует. [[36]](https://www.iso.org/standard/74932.html)

Для производственных активов AAS стандартизирован в **IEC 63278-1:2023** и предназначен для стандартизованного цифрового представления физических, цифровых и нематериальных промышленных активов, включая оборудование и полный жизненный цикл. Поэтому AAS удачно связывает PLM/MES/ERP с метаграфом, но не заменяет городскую GIS/BIM модель. [[12]](https://webstore.iec.ch/en/publication/65628?trk=public_post_comment-text)

FMI 3.0 и SSP 2.0 составляют хороший **simulation federation layer**: FMI определяет переносимый интерфейс динамической модели, а SSP — структуру системы связанных моделей, signal flow и параметризацию. Это особенно полезно для связанной симуляции «энергосистема ↔ транспорт ↔ гидросистема ↔ производство», но FMI не является источником истины о самих объектах. [[11]](https://fmi-standard.org/docs/3.0/)

Для web-scale визуализации 3D Tiles 1.1 оптимизирован под потоковую передачу крупного 3D-контента. Он должен быть **presentation/runtime representation**, а не authoritative engineering model: исходная BIM/GIS/CAD-информация остаётся в IFC, spatial DB, STEP и доменных моделях. [[37]](https://docs.ogc.org/cs/22-025r4/22-025r4.html?swpmtx=78415a4ea7d36d033d0c2f7826be6fe6&swpmtxnonce=6b73bd11f3)

Современное определение digital twin также требует осторожности с термином. Британское правительство с 2025 года определяет digital twin как цифровое представление реального объекта/среды/процесса с двусторонним информационным потоком в темпе, подходящем для принимаемого решения. Поэтому статическая IFC-модель, 3D Tiles сцена или SysML-архитектура сами по себе — **не цифровой двойник**. [[38]](https://www.gov.uk/government/publications/digital-twin-definition/digital-twin-official)

Практическая схема должна быть такой:

```text
                    METAPROJECT KNOWLEDGE GRAPH
                           canonical IDs
                                │
       ┌────────────────────────┼────────────────────────┐
       │                        │                        │
 Strategy/EA                 Engineering             Territory
 ArchiMate                   SysML v2                GIS/PostGIS
       │                        │                        │
       ├─────────── trace / realizes / locatedAt ──────┤
       │                        │                        │
 Requirements ───────────── Assets ───────────── BIM / IFC
 StrictDoc                  asset registry             │
       │                        │                       │
       ├──────── verifies ──────┼──── represents ──────┤
       │                        │                       │
    STEP/AP242              AAS/PLM                 CityGML
    machines               industry                LandInfra
       │                        │                       │
       └────────── simulations: FMI / SSP ─────────────┘
                                │
                         operational data
                         ERP/MES/SCADA/IoT
```

Здесь «граф» содержит ссылки и provenance, но не обязательно миллиарды граней геометрии или телеметрию.

## Архитектура документации «Омска — столицы мира»

### Иерархия L0–L6

Предлагаю семь уровней, потому что L0–L5 плохо разделяет городской объект, инженерную систему и component-level engineering.

| Уровень | Содержание | Основные модели |
| --- | --- | --- |
| **L0 — Mission / Constitution** | миссия, ценности, stakeholder outcomes, ограничения, показатели региона | стратегия, ISO 371xx, ArchiMate Motivation |
| **L1 — Renovation Domains** | ~20 направлений реновации, capabilities, владельцы, KPI, зависимости | ArchiMate, portfolio model |
| **L2 — Programmes / Megaprojects** | «Омское море», каналы, терраполисы, хабы, кластеры, Киберплан | ArchiMate + SysML SoS + programme management |
| **L3 — Systems / Territories / Facilities** | гидросистема, энергосистема, транспортная сеть, завод, район, учреждение | SysML v2, GIS, CityGML, LandInfra, BIM |
| **L4 — Assets / Buildings / Equipment** | здания, мосты, насосные станции, станки, транспорт, мегамашины | IFC, SysML, STEP, AAS |
| **L5 — Components / Materials / Operations** | механизмы, узлы, детали, материалы, BOM/BOP, строительные операции | STEP AP242, PLM, BOM/BOP, manufacturing models |
| **L6 — Operations / Actors / Events** | фактическая эксплуатация, организации, должности, команды, сервисы, события | BPMN/process models, ERP/MES, operational graph |

**Люди не следует декомпозировать как «детали системы».** На L0–L3 моделируются stakeholders, роли, полномочия, учреждения и типы взаимодействий; персональные записи живых граждан должны храниться отдельно под режимом персональных данных и не становиться узлами открытого инженерного графа.

Связи должны быть не свободным текстом, а небольшим контролируемым словарём отношений:

```text
Goal
 ├─ decomposesTo → RenovationDirection
 ├─ measuredBy   → Indicator
 └─ realizedBy   → Programme

Programme
 ├─ delivers     → System
 ├─ consumes     → BudgetEnvelope
 ├─ scheduledBy  → Milestone
 └─ governedBy   → Organisation

System
 ├─ satisfies    → Requirement
 ├─ comprises    → Asset
 ├─ interfacesWith → System
 └─ occupies     → SpatialObject

Asset
 ├─ representedBy → IFC / STEP / AAS / GIS resource
 ├─ installedAt   → SpatialObject
 ├─ classifiedAs  → ClassificationCode
 └─ maintainedBy  → Organisation
```

Для внутреннего identity нельзя использовать IFC GlobalId как глобальный ID проекта: IFC GUID относится к IFC-сущности. Правильнее выдать каждой концептуальной сущности **canonical ID**, например `omsk:asset:01J...`, а IFC GlobalId, STEP ID, cadastral identifier, AAS identifier и внешние IDs хранить как aliases. IEC 81346-1:2022 следует применять для reference designation физических и функциональных объектов оборудования и установок: стандарт специально определяет системное структурирование и однозначные reference designations. [[39]](https://www.iso.org/standard/82229.html)

Практичная политика ID:

```text
canonical_id: omsk:asset:01JXYZ...
kind: PumpStation
name: Насосная станция НС-07

identifiers:
  - scheme: IEC81346
    value: "=OMS-WATER==PS07"
  - scheme: IFC_GLOBALID
    value: "3hk..."
  - scheme: CADASTRE
    value: "..."
  - scheme: AAS
    value: "https://id.omskmir.ru/aas/ps07"
```

**ULID** удобнее UUIDv4 для человекочитаемой хронологии и индексирования, но это проектное решение, не международное требование. В правовых документах необходимо сохранять официальные идентификаторы Росреестра, КСИ и государственных информационных систем независимо от внутреннего canonical ID.

### Source of truth

Принцип должен быть **single authoritative source per fact type**, а не «одна база на весь проект»:

| Информация | Authoritative source |
| --- | --- |
| миссия, политика, направления | Git / strategy repository |
| архитектурные capabilities | ArchiMate model |
| инженерная системная архитектура | SysML v2 package |
| требования | StrictDoc |
| термины и типы сущностей | LinkML + ontology repository |
| координаты / территории | PostGIS/GIS |
| BIM built asset | IFC-authoring/CDE; exchange baseline IFC |
| машина / изделие | PLM/STEP/AP242 |
| оборудование в эксплуатации | asset registry/AAS |
| бюджетные транзакции | ERP/финансовая система |
| календарный факт выполнения | programme/project system |
| документы экспертизы | юридически значимая система/CDE |
| связи между доменами | knowledge graph generated from authoritative sources |

Это устраняет главную ошибку «цифрового двойника всего»: граф не должен становиться вторым, расходящимся источником всех полей.

### Комплекс документов

Минимальный baseline метапроекта:

`Metaproject Charter` и стратегия.

`Architecture Description` с viewpoints.

Каталог направлений реновации.

Portfolio/programme register.

Requirement baseline.

System/asset breakdown structures.

GIS master model и spatial reference policy.

BIM information requirements / BEP / CDE rules.

Interface Control Documents.

Register of organisations/roles.

Risk / assumption / issue / dependency register.

Decision/ADR register.

Standards applicability matrix.

Classification and ID policy.

Ontology/glossary.

Data provenance register.

Verification/validation plan and reports.

Change/configuration management plan.

Digital twin use-case catalogue.

Security/data-classification policy.

ISO 29481-1:2025 особенно полезен для описания каждого data exchange use case; ISO 19650 — для BIM information management; ISO 21500/21502 — для контекста portfolio/programme/project management и управления проектами. [[40]](https://www.iso.org/standard/88515.html)

### Федерация вместо «свалки документов»

Каждое направление получает **Domain Owner** и свой bounded context. Центральная команда владеет только:

```text
ID policy
ontology core
architecture principles
cross-domain interfaces
standards registry
global requirements
portfolio registry
metaproject graph
CI contracts
```

Доменные команды владеют:

```text
domain requirements
domain SysML packages
domain GIS layers
BIM/STEP models
operational data contracts
domain ontology extensions
verification evidence
```

Это близко к тому, как современные National Digital Twin инициативы уходят от единой центральной модели к инфраструктуре безопасного обмена между существующими системами; британская National Node Net в 2026 прямо позиционируется как инфраструктура, позволяющая участникам сохранять свои системы и источники данных. [[41]](https://gds.blog.gov.uk/2026/10/05/building-the-foundations-for-better-data-sharing-across-the-uk/)

## Инструменты, форматы и vendor-neutral стек

### Практическая оценка инструментов

**SysML v2.** SysON — наиболее интересный open-source кандидат для визуального SysML v2. Eclipse описывает его как web-based editor с graphical/textual/form editors; документация ветки 2026.9.0 подтверждает актуальную разработку. При этом SysON всё ещё развивается, поэтому CLI/text-based SysML v2 и официальный OMG interchange/API нужно сохранять как страховку от инструмента. ESA в 2026 опубликовала GSEF-v3 — production-ready web-based SysML v2 framework на основе SysON, что является значимым подтверждением применения платформы за пределами демонстрационных примеров. [[42]](https://projects.eclipse.org/projects/modeling.syson)

**Gaphor** — зрелый Apache-2.0 UML/SysML инструмент, но его SysML относится к существующей UML/SysML экосистеме, а не делает его заменой нативного SysML v2 toolchain. Его разумно использовать как резерв для diagrams/modeling, но не master-tool SysML v2. [[43]](https://gaphor.org/)

**StrictDoc** наиболее соответствует вашей установке «текст — источник истины»: plain text в Git, traceability, HTML и другие exports, ReqIF и API. Doorstop также Git-native и хранит linkable items как YAML; Sphinx-Needs сильнее там, где инженерные сущности тесно интегрированы с документацией Sphinx и требуется extensible schema/API. [[44]](https://strictdoc-project.github.io/)

**ReqIF 1.2** остаётся официальной OMG specification requirements interchange. Его нужно рассматривать как обменный формат, а не авторитетную master-модель требований. [[45]](https://www.omg.org/spec/ReqIF/1.2/About-ReqIF)

**IfcOpenShell/Bonsai.** Репозиторий IfcOpenShell лицензирован LGPL и содержит C++/Python API, IfcConvert, BCF, BIM authoring и CLI-инструменты; в 0.9.0 добавлен новый viewer и переработана производительность. Это один из наиболее сильных OSS-компонентов всего предлагаемого стека. [[46]](https://github.com/ifcopenshell/ifcopenshell)

**QGIS/PostGIS/GeoServer** — зрелая GIS-связка. На момент исследования QGIS 4.4.0 выпущен 20 ноября 2026, при этом официальный LTR — 3.44.16; PostGIS 3.7.1 вышел 23 декабря 2026; GeoServer stable 3.0.3 — 16 декабря 2026. Для production я бы начинал с поддерживаемых LTR/стабильных версий, не автоматически с максимально новых major releases. [[9]](https://qgis.org/download/?trk=public_post_comment-text)

**LadybugDB.** Это не выдуманный проект и не старое имя Kuzu: Kuzu был архивирован в октябре 2025, после чего Ladybug стал активным fork/successor; проект использует property graph и Cypher, имеет MIT-лицензированный код. Для локального graph/GraphRAG он интереснее Neo4j CE, если нужна embeddable архитектура без серверного операционного слоя. [[47]](https://github.com/LadybugDB/ladybug/blob/main/README.md)

**Neo4j CE** остаётся возможным зрелым серверным вариантом, но Community Edition GPLv3; это требует юридической проверки, особенно если Киберплан превратится в распространяемый продукт. [[48]](https://neo4j.com/faq/)

**Jena/RDF4J** лучше property graph там, где нужны RDF semantics, SPARQL, OWL и SHACL. Jena предоставляет SPARQL 1.1, RDF/OWL и endpoint; RDF4J имеет актуальную линейку releases и серверные компоненты. [[49]](https://jena.apache.org/)

**Protégé/WebProtégé** — редактор онтологий, а не production knowledge graph. Stanford подтверждает OWL 2 support, reasoning и collaborative WebProtégé. [[50]](https://protege.stanford.edu/)

Для PLM/ERP/MES я не рекомендую на L0 фиксировать один продукт. ERPNext/Odoo/InvenTree могут применяться в пилотах, но semantic contracts должны быть внешними: AAS, STEP, canonical IDs и API. OpenBOM и Solibri являются коммерческими SaaS/desktop продуктами и потому не относятся к основному «полностью локальному open-source» стеку. Sparx Enterprise Architect также коммерческий и может быть интеграционным клиентом, но не должен становиться единственным repository format.

### Форматы обмена

Правило: **формат выбирается по домену, граф хранит ссылку, а не стирает доменную семантику**.

```text
Requirements       ReqIF / StrictDoc structured export
Architecture       SysML v2 textual/API, ArchiMate exchange
BIM                IFC 4.3 + IDS + BCF
City               CityGML
Civil GIS          LandInfra/InfraGML
GIS bulk           GeoPackage / GeoJSON / Parquet
Geospatial APIs    OGC API / WMS where required
Product            STEP AP242
Metrology          QIF where applicable
Industrial twin    AAS/AASX
Simulation         FMI + SSP
Ontology           RDF/Turtle / JSON-LD / OWL / SHACL
Property graph     Cypher/GQL-compatible exports
Analytics          Parquet
Web 3D             glTF + 3D Tiles
Transit            Transmodel/NeTEx/SIRI + GTFS
Energy             IEC CIM profiles
```

`openCypher` следует воспринимать как язык property graph, который постепенно движется к ISO GQL; это не формат долговременного архивного обмена уровня IFC или STEP. [[51]](https://opencypher.org//)

### Git и тяжёлые модели

Git хорошо подходит для:

```text
Markdown
StrictDoc
SysML textual
LinkML
SHACL
RDF/Turtle умеренного размера
JSON/YAML registries
BCF issues
IDS
scripts
CI rules
small GeoPackage test fixtures
```

Большие IFC, STEP, point clouds, rasters, imagery, 3D Tiles и simulation results должны храниться в object storage/CDE с content hashes, immutable baselines и manifest-файлами в Git. Git LFS допустим в небольшом масштабе, но превращать Git в хранилище многотерабайтного городского двойника нельзя.

Пример manifest:

```text
artifact_id: omsk:artifact:01J...
asset_id: omsk:asset:01J...
role: authoritative_exchange
format: IFC4.3
revision: B03
sha256: "..."
uri: "s3://..."
generated_from:
  - source_model_revision: "..."
validated_by:
  - ids: "OMSK-BIM-BASELINE-001"
  - ifc_schema: "IFC4X3_ADD2"
provenance:
  actor: "bim-team"
  commit: "..."
  timestamp: "..."
```

## Примеры нотаций и структуры репозитория

### SysML v2: верхний уровень SoS

Следующий фрагмент основан на официальном синтаксисе `part def`, `part`, `requirement`, `subject` и `require constraint`, которые присутствуют в официальных примерах OMG SysML v2. **Конкретный пример «Омского моря» является иллюстративным и в рамках этого исследования не прогонялся через SysML v2 parser**, поэтому его следует считать design sketch, а не parser-certified model. [[52]](https://github.com/Systems-Modeling/SysML-v2-Release/blob/master/sysml/src/examples/Vehicle%20Example/SysML%20v2%20Spec%20Annex%20A%20SimpleVehicleModel.sysml)

```text
package OmskMetaproject {

    part def Metaproject;
    part def TerritorialSystem;
    part def WaterSystem;
    part def EnergySystem;
    part def TransportSystem;
    part def IndustrialSystem;

    part 'OmskCapitalOfWorld' : Metaproject {
        part territory : TerritorialSystem;
        part omskSea : WaterSystem;
        part energy : EnergySystem;
        part transport : TransportSystem;
        part industry : IndustrialSystem;
    }

    requirement WaterEnergyIntegration {
        subject omskSea : WaterSystem;
        doc /*
          Water infrastructure shall expose agreed
          interfaces to energy, transport and territorial systems.
        */
    }
}
```

Для реальной модели `WaterSystem`, интерфейсы, flows, ports, requirements и allocations должны быть вынесены в отдельные packages. Не следует помещать каждую насосную задвижку мегапроекта в один SysML repository.

### ArchiMate: направления и программы

Концептуально:

```text
Driver:
  Need for regional transformation

Goal:
  Sustainable super-agglomeration

Capabilities:
  Territorial Renovation
  Energy Renovation
  Industrial Renovation
  Transport Renovation
  Public Planning

Courses of Action:
  Omsk Sea Programme
  Terrapolis Programme
  Industrial Cluster Programme
  Cyberplan Programme

Work Packages:
  Feasibility Study
  Hydrogeological Survey
  Mega-machine Pilot
  Digital Planning Platform

Outcomes:
  Water security
  New development areas
  Industrial capacity
  Reduced logistics cost
```

ArchiMate должен отвечать «зачем, кем и через какие capabilities/programmes», а SysML — «какую систему строим и как взаимодействуют её составляющие».

### LinkML

Иллюстративная схема, которую уже можно сделать машинно-проверяемой:

```text
id: https://omskmir.ru/schema/metaproject
name: omsk_metaproject
prefixes:
  omsk: https://id.omskmir.ru/
  linkml: https://w3id.org/linkml/

default_prefix: omsk

classes:

  Entity:
    attributes:
      id:
        identifier: true
        required: true
        range: uriorcurie
      name:
        required: true
        range: string

  RenovationDirection:
    is_a: Entity
    attributes:
      projects:
        range: Project
        multivalued: true

  Project:
    is_a: Entity
    attributes:
      realizes:
        range: RenovationDirection
      assets:
        range: Asset
        multivalued: true

  Asset:
    is_a: Entity
    attributes:
      equipment:
        range: Equipment
        multivalued: true
      located_at:
        range: SpatialObject

  Equipment:
    is_a: Asset
    attributes:
      materials:
        range: Material
        multivalued: true
      processes:
        range: Process
        multivalued: true

  Institution:
    is_a: Entity
    attributes:
      roles:
        range: Role
        multivalued: true

  Role:
    is_a: Entity

  Material:
    is_a: Entity

  Process:
    is_a: Entity

  SpatialObject:
    is_a: Entity
```

В отличие от SysML-примера, такой LinkML YAML можно сравнительно легко сделать CI-проверяемым, поскольку LinkML официально предназначен для YAML schema authoring, validation и генерации RDF/JSON и других представлений. [[53]](https://linkml.io/linkml/)

### Матрица трассируемости

| Requirement | Goal | Programme | System | Asset/model | Verification |
| --- | --- | --- | --- | --- | --- |
| `REQ-HYD-001` | `GOAL-WATER-01` | Omsk Sea | WaterSoS | GIS + IFC hydro assets | hydraulic simulation |
| `REQ-TRN-014` | `GOAL-MOB-02` | Logistics Hub | TransportSoS | LandInfra/IFC | capacity model |
| `REQ-MEG-088` | `GOAL-IND-04` | Megamachine | Excavation System | SysML + STEP | FEM/test |
| `REQ-ENE-021` | `GOAL-ENE-01` | Energy Renovation | Grid | CIM | load-flow |

Матрица должна **генерироваться из графа**, а не редактироваться вручную. В CI проверяется, например:

```text
каждое approved Requirement
    → имеет owner
    → имеет source/provenance
    → связано минимум с одним design element
    → имеет verification method

каждый L2 Programme
    → реализует минимум одну Goal
    → имеет budget owner
    → имеет spatial scope либо explicit "non-spatial"
    → имеет risk baseline

каждый IFC baseline
    → проходит schema validation
    → проходит IDS
    → все critical objects имеют canonical asset ID
```

### Рекомендуемый monorepo/federated layout

```text
omsk-world/
├── README.md
├── governance/
│   ├── charter/
│   ├── architecture-principles/
│   ├── standards/
│   ├── id-policy/
│   ├── data-classification/
│   ├── change-management/
│   └── adr/
│
├── strategy/
│   ├── mission/
│   ├── stakeholders/
│   ├── goals/
│   ├── indicators/
│   └── archimate/
│
├── renovation/
│   ├── governance/
│   ├── information/
│   ├── digital/
│   ├── social/
│   ├── ecology/
│   ├── security/
│   ├── science/
│   ├── education/
│   ├── medicine/
│   ├── culture/
│   ├── economy/
│   ├── industry/
│   ├── agriculture/
│   ├── construction/
│   ├── utilities/
│   ├── energy/
│   ├── territory/
│   ├── transport/
│   ├── sport/
│   └── tourism/
│
├── programmes/
│   ├── omsk-sea/
│   │   ├── charter/
│   │   ├── requirements/
│   │   ├── sysml/
│   │   ├── interfaces/
│   │   ├── gis/
│   │   ├── bim-manifests/
│   │   ├── simulation/
│   │   └── adr/
│   ├── terrapolis/
│   ├── megamachine/
│   └── cyberplan/
│
├── domains/
│   ├── water/
│   ├── energy/
│   ├── transport/
│   ├── buildings/
│   ├── manufacturing/
│   └── institutions/
│
├── ontology/
│   ├── linkml/
│   ├── rdf/
│   ├── shacl/
│   ├── mappings/
│   └── glossary/
│
├── registries/
│   ├── goals.yaml
│   ├── projects.yaml
│   ├── systems.yaml
│   ├── assets.yaml
│   ├── institutions.yaml
│   ├── interfaces.yaml
│   └── standards.yaml
│
├── requirements/
│   ├── global/
│   └── strictdoc.toml
│
├── integrations/
│   ├── ifc/
│   ├── citygml/
│   ├── step/
│   ├── aas/
│   ├── cim/
│   ├── reqif/
│   └── graph/
│
├── generators/
│   ├── docs/
│   ├── graph/
│   ├── diagrams/
│   ├── traceability/
│   └── dashboards/
│
├── schemas/
│   ├── jsonschema/
│   ├── ids/
│   └── sql/
│
├── docs/
│   ├── mkdocs.yml
│   └── src/
│
└── ci/
    ├── validate-ids.py
    ├── validate-links.py
    ├── validate-linkml.py
    ├── validate-ifc.py
    ├── validate-gis.py
    ├── validate-provenance.py
    └── build-docs.py
```

При масштабировании `programmes/*`, BIM и GIS должны становиться отдельными repositories; корневой repository превращается в **architecture/governance repo**, а graph builder читает их manifests по версии.

## Реальные кейсы и уроки для Омска

**Crossrail** особенно важен как аналог не по масштабу города, а по дисциплине информации. Проект сознательно создавал «virtual railway» вместе с физической железной дорогой и строил Common Data Environment. В опубликованном case study главный урок сформулирован не как наличие одной инновационной программы, а как комбинация interoperable software, процессов и стандартов; среди практик — client ownership of data, requirements from the start, asset breakdown/classification и data-centric CDE. Это почти прямое подтверждение предлагаемой композиционной архитектуры. [[54]](https://majorprojects.org/resources/crossrail-development-bim-environment/)

**HS2** продолжил идею virtual railway и lifecycle digital assets: официальные материалы описывают Digital Engineering/BIM как совместное производство и управление цифровыми активами и предусматривают передачу digital twin в эксплуатацию. Практика туннелей показывает 3D/BIM-модели как будущую основу asset management, а не как единственную модель всей программы. [[55]](https://assets.hs2.org.uk/wp-content/uploads/2018/03/Supply-Chain-FAQ_2022-updated-Aug-22_v2025.pdf#page=31)

**Virtual Singapore** — пример именно городской spatial/data twin: GovTech описывает общий детальный 3D model, интеграцию геоданных, environmental/population information и real-time sensor data для simulations. Это подтверждает эффективность GIS/3D twin для planning, но не показывает единой модели промышленных деталей, экономики и общества. [[56]](https://www.tech.gov.sg/technews/5-things-to-know-about-virtual-singapore/)

**Helsinki** называет свои 3D City Models digital twin; официальный городской сайт указывает источниками map/geographic data, registers, point clouds, aerial imagery и building models. В декабре 2026 город подчёркивал ценность высококачественных interoperable data и почти 40-летнюю эволюцию 3D-моделирования. Урок: городской двойник — многолетняя инфраструктура данных, а не разовый «полный 3D Омск». [[57]](https://www.hel.fi/en/decision-making/information-on-helsinki/maps-and-geospatial-data/helsinki-3d)

**Barcelona** уже развивает vCity как urban digital twin platform с 70 interoperable data layers и пилотами mobility/accessibility. Важно, что это сценарно ориентированный pilot, а не абстрактная попытка моделировать все свойства города одновременно. [[58]](https://www.barcelona.cat/innovacio/en/barcelonas-digital-twin)

**UK National Digital Twin Programme** наиболее близок к нужной философии. Он развивает standards/processes/tools для экосистемы twins, требует безопасного обмена информацией и в 2026 продвигает National Node Net как federated data-sharing infrastructure, не требующую заменить существующие системы организаций. [[59]](https://www.gov.uk/government/collections/the-national-digital-twin-programme-ndtp)

**NASA/ESA** подтверждают применимость MBSE как верхнего инженерного слоя: NASA Handbook 1009A 2025 связывает системное моделирование SysML с stakeholder expectations, requirements, verification и validation; ESA в 2026 развивает collaborative SysML v2 framework GSEF-v3 на SysON. Космические организации не моделируют финансовую бухгалтерию или каждую организационную процедуру внутри SysML — это полезное предупреждение против чрезмерного расширения MBSE. [[60]](https://standards.nasa.gov/standard/nasa/nasa-hdbk-1009)

**NEOM** следует использовать осторожно. Публичные материалы NEOM подтверждают federated data centers, connectivity, AI/robotics и digital infrastructure ambitions, но этого недостаточно, чтобы утверждать, что существует открыто документированная единая MBSE/BIM/GIS methodology NEOM. Поэтому NEOM — пример заявленного digital-first мегапроекта, но не проверенная эталонная методология для вашего информационного каркаса. [[61]](https://www.neom.com/en-us/our-business/sectors/technology-and-digital)

Именно реальный опыт Crossrail, Helsinki, Singapore, Barcelona и UK NDTP показывает повторяющуюся закономерность: успешная система строится вокруг **requirements + information governance + domain models + interoperable data**, а не вокруг универсального программного продукта.

## Российский нормативный контур и governance

Для проектов капитального строительства в России международный stack должен дополняться, а не заменять российскими требованиями. Постановление Правительства РФ № 614 от 17 мая 2024 года устанавливает правила формирования и ведения информационной модели ОКС, состав документов и требования к электронным форматам; оно действует с 1 сентября 2024 года до 1 сентября 2030 года. Постановление № 331 от 5 марта 2021 года определяет случаи обязательного формирования и ведения информационных моделей и действует до 1 сентября 2029 года. Для каждого фактического проекта применимость должна проверяться юридически по виду объекта, финансированию и дате договора. [[62]](https://base.garant.ru/409038854/)

ГОСТ Р 10.00.00.00-2023 устанавливает структуру российской Единой системы информационного моделирования в градостроительной деятельности. В 2026 появился ГОСТ Р 10.00.00.02-2026, который прямо описывает переход от документоориентированного к моделе- и датаориентированному подходу. Это очень хорошо согласуется с предлагаемой архитектурой, но конкретная применимость каждой части ЕСИМ должна проверяться по актуальному каталогу Росстандарта. [[63]](https://protect.gost.ru/gost/details/530613f1-d920-43d0-8ed3-10cca20282e1)

ГОСТ Р 21.101-2020 остаётся базовым СПДС-стандартом по проектной и рабочей документации и внесению изменений. ГОСТ Р 10.0.02-2019 соответствует более старому ISO 16739-1:2018, поэтому его нельзя автоматически интерпретировать как российскую нормативную поддержку всех возможностей международного IFC 4.3/ISO 16739-1:2024. Именно здесь важно различать «текущую международную спецификацию» и «действующий национальный нормативный reference». [[64]](https://protect.gost.ru/gost/details/0ce6f9d3-be0c-45d5-b8c3-e0c3da631509)

Классификатор строительной информации **КСИ** юридически значим в случаях обязательного формирования информационной модели. Федеральный центр нормирования сообщил о новой версии КСИ 21 декабря 2026 года и связывает коды КСИ с нормативными требованиями и элементами информационных моделей. Поэтому CI метапроекта должен уметь хранить и проверять КСИ codes наряду с международными classifications. [[65]](https://www.consultant.ru/document/cons_doc_LAW_361165/83f29bc428d9eb0f0574e6b8a70b2015c1a2ddfe/)

Рекомендуемая governance-модель:

| Роль | Ответственность |
| --- | --- |
| Chief Metaproject Architect | L0–L2, architecture principles, cross-domain decisions |
| Chief Systems Engineer | SoS, SysML, requirements/interfaces |
| Domain Architect | модель конкретного направления |
| Information Manager | ISO 19650/CDE/data contracts |
| BIM Manager | IFC/IDS/BCF/LOIN |
| GIS Lead | spatial truth, CRS, GIS services |
| Ontology/Data Architect | LinkML/RDF/SHACL/mappings |
| Configuration Manager | baselines/releases/change |
| Programme Controls | cost/schedule/risk |
| Verification Lead | evidence and acceptance |
| Security/Data Protection | classification, PII, access |
| AI Agents | draft/change proposals/validation, без final authority |

**Single Owner Principle:** у факта должен быть один authoritative owner; у сущности может быть много views. Например, стоимость проекта принадлежит financial system, геометрия корпуса — BIM, координаты участка — GIS, requirement — requirements repository, а knowledge graph лишь связывает эти факты.

ИИ-агентам OpenCode лучше выдать contract-based Skills:

```text
skill.requirements
  read StrictDoc
  propose requirement
  trace links
  cannot approve baseline

skill.sysml
  edit defined packages
  run parser
  cannot invent numeric parameter

skill.bim
  inspect IFC
  run IDS/IfcOpenShell checks
  may create BCF issue
  cannot silently modify authoritative IFC

skill.ontology
  modify LinkML/SHACL
  run validation
  migration required for breaking schema changes

skill.research
  every external fact requires provenance
  normative claim requires primary source

skill.release
  read-only except generated artifacts
  human approval required
```

Числовые значения должны иметь machine-readable provenance:

```text
value: 1250
unit: MW
status: hypothesis
source:
  type: engineering_assumption
  document: ADR-ENE-004
confidence: preliminary
approved_by: null
```

CI должен запрещать перевод `status: hypothesis` в contractual/approved без source и reviewer.

Для персональных данных и коммерческой тайны knowledge graph должен содержать **references и access labels**, но не зеркалировать чувствительные payloads в общий GraphRAG. Городской «граф людей» без строгого purpose limitation и правового основания создаст гораздо больше риска, чем инженерной пользы.

## MVP, риски и программа первых девяноста дней

### Какие вертикальные срезы взять первыми

Лучший первый пилот — **«Территория → Омское море → гидросистема → мегамашина»**. Он принуждает stack одновременно связать strategy, GIS, требования, SysML, инфраструктуру, BIM/IFC, STEP, оборудование и simulation, то есть проверяет практически все ключевые интерфейсы без необходимости моделировать социальную сферу целиком.

Второй срез — **«Энергетика ↔ ЖКХ ↔ транспорт»**. Он проверит IEC CIM, GIS-network models, asset registry и cross-domain dependencies.

Третий — **«Киберплан ↔ portfolio ↔ общественные учреждения»**. Он проверит ArchiMate, ontology, BPMN/processes, requirements, indicators и governance, не смешивая персональные данные с инженерной моделью.

Не следует первым делать «цифровой двойник всего Омска»: UK NDTP прямо рекомендует incremental delivery с measurable benefits, а Barcelona развивает twin через конкретные pilots. [[66]](https://www.gov.uk/government/publications/what-a-digital-twin-is-and-how-you-can-contribute/national-digital-twin-programme-ndtp-principles)

### План на девяносто дней

**Дни 1–30: метамодель и правила.**

Создать `architecture-governance` repository; зафиксировать L0–L6, entity types, canonical ID, ownership, lifecycle statuses и vocabulary отношений. Поднять LinkML-schema, StrictDoc, Archi repository, PostGIS и минимальный graph builder. Зафиксировать стандарты в registry со статусами `published / draft / project / obsolete / under-review`. Подготовить первый ISO 29481-style exchange use case. ISO 29481-1:2025 непосредственно предназначен для фиксации business context и exchange requirements. [[67]](https://www.iso.org/standard/88515.html)

Definition of Done месяца:

```text
100 % L0–L2 сущностей имеют canonical ID
100 % направлений имеют owner
каждый пилот имеет goals + requirements + spatial scope
CI проверяет LinkML и links
есть automated traceability page
нет критичных сущностей без provenance
```

**Дни 31–60: первый вертикальный срез.**

Создать top-level SysML v2 model водно-территориальной SoS, связать с requirements; GIS — реальный или концептуальный polygon/alignments «Омского моря» и каналов; мегамашина — reuse существующей SysML/STEP-методологии; создать 10–50 canonical assets; подключить IFC test asset; автоматизировать IFC schema + IDS checks. IFC 4.3/ISO 16739-1:2024 и IDS обеспечивают открытый, машинно-проверяемый обмен. [[68]](https://www.buildingsmart.org/standards/bsi-standards/industry-foundation--classes/)

Definition of Done:

```text
Goal → Programme → Requirement → System → Asset
                       ↓
                      GIS
                       ↓
                 IFC/STEP artifact
                       ↓
                  verification
```

должна проходить полностью хотя бы для 20–30 representative chains.

**Дни 61–90: federation и Cyberplan read-model.**

Добавить energy/transport domain prototype; ETL графа; web viewer с CesiumJS; GraphRAG только поверх approved snapshots; дашборд coverage; registry of decisions; RBAC; signed release manifests. Киберплан на этой стадии должен быть **read/analysis/proposal layer**, а не автономным органом, изменяющим authoritative records.

Критерии перехода к масштабированию:

```text
≥95 % approved requirements have owner + provenance
≥90 % cross-domain interfaces have explicit contracts
100 % generated reports reproducible from Git + artifact manifests
0 critical ID collisions
all pilot IFCs pass agreed IDS profiles
all releases have immutable baseline
AI-generated claims identifiable by provenance
one restore-from-zero rehearsal completed
```

### Главные риски и контрмеры

| Риск | Что произойдёт | Контрмера |
| --- | --- | --- |
| «Модель всего сразу» | миллионы слабополезных объектов | use-case-driven federation |
| единая мегабаза | lock-in и bottleneck | authoritative domain sources + graph references |
| SysML как язык всего | модель станет нечитаемой | SysML только engineering/SoS |
| RDF как язык всего | чрезмерная онтологическая сложность | LinkML core + ограниченный OWL |
| BIM как городская база | BIM не выдержит весь geospatial/runtime scope | IFC ↔ GIS federation |
| Graph как source of truth | расхождение копий | graph generated/read model |
| неуправляемые IDs | невозможность трассировки | canonical IDs + alias registry |
| терабайты в Git | деградация репозитория | object storage/CDE + hashes |
| AI hallucinations | фиктивные параметры/нормативы | provenance + typed status + CI + human review |
| устаревшая модель | «цифровое кладбище» | owner + freshness SLA |
| vendor lock-in | дорогая миграция | open formats + conformance tests |
| ложный «digital twin» | красивая 3D-сцена без decision value | каждый twin обязан иметь use case и measured benefit |
| персональные данные | правовые и этические риски | separation, RBAC, minimisation |
| нормативный конфликт | модель не проходит экспертизу | Russian compliance layer отдельно от international engineering layer |

### Что уже существует, а что придётся создать

**Не нужно создавать заново:** язык жизненного цикла, SysML, ArchiMate, IFC, GIS standards, CityGML, LandInfra, LADM, transport standards, energy CIM, RDF/OWL/SHACL, AAS, FMI, requirements interchange и BIM information management уже стандартизированы в достаточной степени. [[69]](https://www.iso.org/standard/81702.html)

**Для «Омска — столицы мира» придётся создать собственное:**

metamodel profile OMSK-MEA;

канонический каталог типов сущностей и relations;

L0–L6 decomposition rules;

IDs и naming convention;

ontology mappings между SysML/IFC/GIS/STEP/AAS/ERP;

portfolio model ~20 направлений;

information exchange contracts;

lifecycle/status model;

CI conformance rules;

provenance model;

правила агентного доступа;

mapping российских КСИ/СПДС/ЕСИМ на international stack;

domain-specific profiles для гидротехники, мегамашин, terrapolis, Cyberplan;

правила, когда сущность достаточно моделировать ссылкой, а когда нужна полноценная digital model.

### Итоговая рекомендация

Для «Омска — столицы мира» целесообразно назвать методологию не «BIM города» и не «SysML мегаполиса», а, например, **Федеративная модельно-ориентированная инженерия мегапроекта — OMSK-MEA**.

Её нормативный каркас:

```text
ISO 371xx                         городские outcomes / governance
        │
ArchiMate + portfolio             стратегия / capabilities / programmes
        │
ISO 15288 + 21839/21841           lifecycle / SoS
        │
SysML v2                          инженерная архитектура
        │
┌───────┼─────────┬──────────┬───────────┐
GIS   IFC/BIM   STEP/AAS   CIM       domain standards
│       │          │         │
└───────┴──────────┴─────────┴────────────┘
              canonical IDs
                   │
      LinkML / RDF / SHACL / graph
                   │
          digital thread / APIs
                   │
       Cyberplan / Universo Platformo
```

Главное архитектурное решение — **Universo Platformo / Киберплан не должны быть новым универсальным хранилищем всех инженерных данных**. Они должны стать orchestration, navigation, analysis и decision-support layer над федерацией authoritative models. Это позволит заменить SysON, QGIS, IFC authoring system, graph DB или ERP независимо друг от друга без разрушения самой модели метапроекта.

Из двух вариантов основной стек я бы зафиксировал:

**Основной:** ArchiMate/Archi → SysML v2/SysON → StrictDoc → LinkML + SHACL/RDF → LadybugDB + optional Jena → QGIS/PostGIS/GeoServer → IFC 4.3/IfcOpenShell/Bonsai → STEP/AP242 → AAS → FMI/SSP → CesiumJS/3D Tiles → Git/CI/object storage.

**Резервный:** Arcadia/Capella вместо части SysML workflow; Sphinx-Needs вместо StrictDoc; Neo4j CE вместо LadybugDB; RDF4J вместо Jena; коммерческий BIM/CDE или enterprise PLM как authoring/operations layer при сохранении IFC/STEP/AAS interfaces. Лицензионные и interchange constraints каждого продукта должны проверяться отдельно перед production.

Наиболее важный урок подтверждённых кейсов — тот же, что был сформулирован по итогам Crossrail: не одна технология обеспечивает цифровую целостность, а **требования, структурирование активов, interoperable standards, CDE, управление данными и дисциплина жизненного цикла**. [[70]](https://ethz.ch/content/dam/ethz/special-interest/baug/igt/cantieni-dam/documents/colloquia/2016/12/May_EtAl_Bericht_2016.pdf#page=11)

Поэтому ближайшие 90 дней следует тратить не на создание 3D-двойника Омска, а на создание **правил, ID, трассируемости и одного полностью работающего вертикального digital thread** от цели реновации до конкретного актива и доказательства его соответствия. Если этот поток заработает для «Омского моря → гидросистема → мегамашина», архитектура затем масштабируется на энергетику, транспорт, промышленность, учреждения и Киберплан без смены фундаментальной модели.

[[1]](https://www.iso.org/standard/81702.html) [[13]](https://www.iso.org/standard/81702.html) [[19]](https://www.iso.org/standard/81702.html) [[69]](https://www.iso.org/standard/81702.html) ISO/IEC/IEEE 15288:2023 - Systems and software engineering — System life cycle processes

https://www.iso.org/standard/81702.html

[[2]](https://www.gov.uk/government/publications/what-a-digital-twin-is-and-how-you-can-contribute/national-digital-twin-programme-ndtp-principles) [[66]](https://www.gov.uk/government/publications/what-a-digital-twin-is-and-how-you-can-contribute/national-digital-twin-programme-ndtp-principles) National Digital Twin Programme (NDTP) principles - GOV.UK

https://www.gov.uk/government/publications/what-a-digital-twin-is-and-how-you-can-contribute/national-digital-twin-programme-ndtp-principles

[[3]](https://help.opengroup.org/hc/en-us/articles/32115890396562-ArchiMate-Certification-Exam-Q-As) [[17]](https://help.opengroup.org/hc/en-us/articles/32115890396562-ArchiMate-Certification-Exam-Q-As) [[20]](https://help.opengroup.org/hc/en-us/articles/32115890396562-ArchiMate-Certification-Exam-Q-As) ArchiMate® Certification – Exam Q&As – The Open Group

https://help.opengroup.org/hc/en-us/articles/32115890396562-ArchiMate-Certification-Exam-Q-As

[[4]](https://www.omg.org/spec/SysML) [[15]](https://www.omg.org/spec/SysML) [[21]](https://www.omg.org/spec/SysML) About the OMG System Modeling Language Specification Version 2.0

https://www.omg.org/spec/SysML

[[5]](https://strictdoc-project.github.io/) [[44]](https://strictdoc-project.github.io/) StrictDoc

https://strictdoc-project.github.io/

[[6]](https://github.com/linkml/linkml) [[35]](https://github.com/linkml/linkml) GitHub - linkml/linkml: Linked Open Data Modeling Language · GitHub

https://github.com/linkml/linkml

[[7]](https://github.com/LadybugDB/ladybug/blob/main/README.md) [[47]](https://github.com/LadybugDB/ladybug/blob/main/README.md) ladybug/README.md at main · LadybugDB/ladybug · GitHub

https://github.com/LadybugDB/ladybug/blob/main/README.md

[[8]](https://www.buildingsmart.org/standards/bsi-standards/industry-foundation--classes/) [[68]](https://www.buildingsmart.org/standards/bsi-standards/industry-foundation--classes/) Industry Foundation Classes (IFC) - buildingSMART International

https://www.buildingsmart.org/standards/bsi-standards/industry-foundation--classes/

[[9]](https://qgis.org/download/?trk=public_post_comment-text) Download · QGIS

https://qgis.org/download/?trk=public_post_comment-text

[[10]](https://docs.ogc.org/cs/22-025r4/22-025r4.html?swpmtx=78415a4ea7d36d033d0c2f7826be6fe6&swpmtxnonce=6b73bd11f3) [[37]](https://docs.ogc.org/cs/22-025r4/22-025r4.html?swpmtx=78415a4ea7d36d033d0c2f7826be6fe6&swpmtxnonce=6b73bd11f3) 3D Tiles Specification

https://docs.ogc.org/cs/22-025r4/22-025r4.html?swpmtx=78415a4ea7d36d033d0c2f7826be6fe6&swpmtxnonce=6b73bd11f3

[[11]](https://fmi-standard.org/docs/3.0/) Functional Mock-up Interface Specification

https://fmi-standard.org/docs/3.0/

[[12]](https://webstore.iec.ch/en/publication/65628?trk=public_post_comment-text) IEC 63278-1:2023 | IEC

https://webstore.iec.ch/en/publication/65628?trk=public_post_comment-text

[[14]](https://webstore.iec.ch/en/publication/65570) ISO/IEC/IEEE 21839:2019 | IEC

https://webstore.iec.ch/en/publication/65570

[[16]](https://www.omg.org/spec/UAF/1.2/About-UAF/) About the Unified Architecture Framework Specification Version 1.2

https://www.omg.org/spec/UAF/1.2/About-UAF/

[[18]](https://mbse-capella.org/arcadia?trk=article-ssr-frontend-pulse_little-text-block) [[22]](https://mbse-capella.org/arcadia?trk=article-ssr-frontend-pulse_little-text-block) Capella MBSE Tool - Arcadia

https://mbse-capella.org/arcadia?trk=article-ssr-frontend-pulse_little-text-block

[[23]](https://help.opengroup.org/hc/en-us/articles/32726995273362-Understanding-the-TOGAF-Standard) Understanding the TOGAF® Standard – The Open Group

https://help.opengroup.org/hc/en-us/articles/32726995273362-Understanding-the-TOGAF-Standard

[[24]](https://www.iso.org/standard/70428.html) ISO 37123:2019 - Sustainable cities and communities — Indicators for resilient cities

https://www.iso.org/standard/70428.html

[[25]](https://www.iso.org/standard/70302.html) ISO/IEC 30146:2019 - Information technology — Smart city ICT indicators

https://www.iso.org/standard/70302.html

[[26]](https://www.ogc.org/standards/citygml/) CityGML Standard – 3D Urban Data Model & Exchange Format

https://www.ogc.org/standards/citygml/

[[27]](https://www.ogc.org/standards/infragml/) OGC LandInfra / InfraGML - Open Geospatial Consortium

https://www.ogc.org/standards/infragml/

[[28]](https://committee.iso.org/sectors/building-construction/building-information-modelling) ISO - Building information modelling (BIM)

https://committee.iso.org/sectors/building-construction/building-information-modelling

[[29]](https://www.iso.org/standard/88515.html) [[40]](https://www.iso.org/standard/88515.html) [[67]](https://www.iso.org/standard/88515.html) ISO 29481-1:2025 - Building information models — Information delivery manual — Part 1: Methodology and format

https://www.iso.org/standard/88515.html

[[30]](https://technical.buildingsmart.org/standards/bcf//) BIM Collaboration Format (BCF) - buildingSMART Technical

https://technical.buildingsmart.org/standards/bcf//

[[31]](https://www.iso.org/standard/82914.html) ISO 7817-1:2024 - Building information modelling — Level of information need — Part 1: Concepts and principles

https://www.iso.org/standard/82914.html

[[32]](https://www.iso.org/standard/81263.html) ISO 19152-1:2024 - Geographic information — Land Administration Domain Model (LADM) — Part 1: Generic conceptual model

https://www.iso.org/standard/81263.html

[[33]](https://webstore.iec.ch/en/publication/74467) IEC 61970-301:2020+AMD1:2022 CSV | IEC

https://webstore.iec.ch/en/publication/74467

[[34]](https://transmodel-cen.eu/index.php/about/) About – Transmodel

https://transmodel-cen.eu/index.php/about/

[[36]](https://www.iso.org/standard/74932.html) ISO 12006-3:2022 - Building construction — Organization of information about construction works — Part 3: Framework for object-oriented information

https://www.iso.org/standard/74932.html

[[38]](https://www.gov.uk/government/publications/digital-twin-definition/digital-twin-official) Digital Twin (official) - GOV.UK

https://www.gov.uk/government/publications/digital-twin-definition/digital-twin-official

[[39]](https://www.iso.org/standard/82229.html) IEC 81346-1:2022 - Industrial systems, installations and equipment and industrial products — Structuring principles and reference designations — Part 1: Basic rules

https://www.iso.org/standard/82229.html

[[41]](https://gds.blog.gov.uk/2026/10/05/building-the-foundations-for-better-data-sharing-across-the-uk/) Building the foundations for better data sharing across the UK  – Government Digital Service

https://gds.blog.gov.uk/2026/10/05/building-the-foundations-for-better-data-sharing-across-the-uk/

[[42]](https://projects.eclipse.org/projects/modeling.syson) Eclipse SysON | projects.eclipse.org

https://projects.eclipse.org/projects/modeling.syson

[[43]](https://gaphor.org/) Modeling for Everyone | Gaphor

https://gaphor.org/

[[45]](https://www.omg.org/spec/ReqIF/1.2/About-ReqIF) About the Requirements Interchange Format Specification Version 1.2

https://www.omg.org/spec/ReqIF/1.2/About-ReqIF

[[46]](https://github.com/ifcopenshell/ifcopenshell) GitHub - IfcOpenShell/IfcOpenShell: Open source IFC library and geometry engine · GitHub

https://github.com/ifcopenshell/ifcopenshell

[[48]](https://neo4j.com/faq/) Frequently asked questions

https://neo4j.com/faq/

[[49]](https://jena.apache.org/) Apache Jena - Home

https://jena.apache.org/

[[50]](https://protege.stanford.edu/) Protégé

https://protege.stanford.edu/

[[51]](https://opencypher.org//) openCypher · openCypher

https://opencypher.org//

[[52]](https://github.com/Systems-Modeling/SysML-v2-Release/blob/master/sysml/src/examples/Vehicle%20Example/SysML%20v2%20Spec%20Annex%20A%20SimpleVehicleModel.sysml) SysML-v2-Release/sysml/src/examples/Vehicle Example/SysML v2 Spec Annex A SimpleVehicleModel.sysml at master · Systems-Modeling/SysML-v2-Release · GitHub

https://github.com/Systems-Modeling/SysML-v2-Release/blob/master/sysml/src/examples/Vehicle%20Example/SysML%20v2%20Spec%20Annex%20A%20SimpleVehicleModel.sysml

[[53]](https://linkml.io/linkml/) linkml documentation

https://linkml.io/linkml/

[[54]](https://majorprojects.org/resources/crossrail-development-bim-environment/) Crossrail: The Development of the BIM Environment | Major Projects Association

https://majorprojects.org/resources/crossrail-development-bim-environment/

[[55]](https://assets.hs2.org.uk/wp-content/uploads/2018/03/Supply-Chain-FAQ_2022-updated-Aug-22_v2025.pdf#page=31) Supply chain FAQs

https://assets.hs2.org.uk/wp-content/uploads/2018/03/Supply-Chain-FAQ_2022-updated-Aug-22_v2025.pdf

[[56]](https://www.tech.gov.sg/technews/5-things-to-know-about-virtual-singapore/) 5 things to know about Virtual Singapore | Government Technology Agency of Singapore (GovTech Singapore)

https://www.tech.gov.sg/technews/5-things-to-know-about-virtual-singapore/

[[57]](https://www.hel.fi/en/decision-making/information-on-helsinki/maps-and-geospatial-data/helsinki-3d) Helsinki 3D | City of Helsinki

https://www.hel.fi/en/decision-making/information-on-helsinki/maps-and-geospatial-data/helsinki-3d

[[58]](https://www.barcelona.cat/innovacio/en/barcelonas-digital-twin) Barcelona’s digital twin | Innovation | Barcelona City Council

https://www.barcelona.cat/innovacio/en/barcelonas-digital-twin

[[59]](https://www.gov.uk/government/collections/the-national-digital-twin-programme-ndtp) National Digital Twin Programme (NDTP) - GOV.UK

https://www.gov.uk/government/collections/the-national-digital-twin-programme-ndtp

[[60]](https://standards.nasa.gov/standard/nasa/nasa-hdbk-1009) NASA SYSTEMS MODELING HANDBOOK FOR SYSTEMS ENGINEERING | Standards

https://standards.nasa.gov/standard/nasa/nasa-hdbk-1009

[[61]](https://www.neom.com/en-us/our-business/sectors/technology-and-digital) Technology & Digital

https://www.neom.com/en-us/our-business/sectors/technology-and-digital

[[62]](https://base.garant.ru/409038854/) Постановление Правительства Российской Федерации от 17.05.2024 N 614 "Об утверждении Правил формирования и ведения информационной модели объекта капитального строительства, состава сведений, документов и материалов, включаемых в информационную модель объекта капитального строительства и представляемых в форме электронных документов, и требований к форматам указанных электронных документов" | ГАРАНТ

https://base.garant.ru/409038854/

[[63]](https://protect.gost.ru/gost/details/530613f1-d920-43d0-8ed3-10cca20282e1) ГОСТ Р 10.00.00.00-2023 Единая система информационного моделирования. Основные положения — Росстандарт

https://protect.gost.ru/gost/details/530613f1-d920-43d0-8ed3-10cca20282e1

[[64]](https://protect.gost.ru/gost/details/0ce6f9d3-be0c-45d5-b8c3-e0c3da631509) ГОСТ Р 10.0.02-2019 Система стандартов информационного моделирования зданий и сооружений. Отраслевые базовые классы (IFC) для обмена и управления данными об объектах строительства. Часть 1. Схема данных — Росстандарт

https://protect.gost.ru/gost/details/0ce6f9d3-be0c-45d5-b8c3-e0c3da631509

[[65]](https://www.consultant.ru/document/cons_doc_LAW_361165/83f29bc428d9eb0f0574e6b8a70b2015c1a2ddfe/) СТРОИТЕЛЬСТВО \ КонсультантПлюс

https://www.consultant.ru/document/cons_doc_LAW_361165/83f29bc428d9eb0f0574e6b8a70b2015c1a2ddfe/

[[70]](https://ethz.ch/content/dam/ethz/special-interest/baug/igt/cantieni-dam/documents/colloquia/2016/12/May_EtAl_Bericht_2016.pdf#page=11) Crossrail – A Case Study in BIM

https://ethz.ch/content/dam/ethz/special-interest/baug/igt/cantieni-dam/documents/colloquia/2016/12/May_EtAl_Bericht_2016.pdf
