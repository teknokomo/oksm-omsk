# 04. Программные реализации: от IPFS/Elm к Interpretation Network в Universo Platformo

Источники: репозитории `movefasta/suz-dal`, `movefasta/elm-suz-dal`, `movefasta/suzdal`, локальный `upstream-universo-platformo-react` (снимок `tools/fixtures/metahubs-interpretation-network-app-snapshot.json`, документация `docs/en/interpretation-network/*`, `docs/en/architecture/interpretation-network-data-model.md`), пост ВК `wall-114394255_114`.

## 1. Хронология версий (по посту ВК `wall-114394255_66/114`)

Автор перечисляет четыре версии трактовочной сети Суздаль:

| Версия | Описание | Состояние/след |
| --- | --- | --- |
| **00** | бумажные таблицы и цветные ручки | исходный «носитель»; именно с бумажных таблиц началась работа (упоминается в видео «Практикую Будетлянство» и в Telegram) |
| **01** | статические html-таблицы `lmn.rs` | опубликованы; сохранилось 38 содержательных страниц и 126 битых ссылок |
| **10** | динамический сетевой сервис для совместной работы (создавался в 2018–2020, возобновлён в 2026 на `universo.pro`) | прототипы `elm-suz-dal`, `suzdal` (v0.4.4); современная реализация — Interpretation Network в Universo Platformo (снимок 2026-11-06) |
| **11** | коренная замена операционных систем, интернета и ИТ-технологий, «переписанная полностью» | декларация будущего; в Telegram-канале 2026 обсуждаются троичные компьютеры, «надёжнопрограммные» машины, мультифизичные и мультижанровые медиасети и трактовочная сеть как слой моделирования |

В закреплённом посте (2020) и видео «Суздаль-сеть» (2020) описана та же архитектура: децентрализованное файловое хранилище на IPFS, локальная копия у пользователя, обмен версиями и слияние, коллективное уточнение конспектов, веб- и десктоп-клиент (Electron + IPFS), браузерный интерфейс.

## 2. `movefasta/suz-dal` — первый прототип (Elm 0.18 + IPFS)

- В текущем `master` файлы удалены (`3622f8e Delete elm-package.json`), но история сохраняет ранний `README.md` и `Main.elm` (Elm 0.18, `elm-lang/html`, `elm-lang/http`).
- `README.md` (история `7a4cfb5`): «Трактовочная сеть представляет собой обычное файловое хранилище IPFS, интуитивно понятное любому пользователю персонального компьютера». Описана структура `этап/строение/уровень/спирогранник/спираль/таблица/строка/ячейка`, 6 этапов, 6 строений (0-й этап — 1 строение? в тексте «первый этап — 1 строение, шестой — 6»), 6 уровней, 1|2|3|4|6 спирогранников, 2 цветика, 4|6 таблиц, 1–7 строк, 2–7 ячеек; IPFS MerkleDAG-объекты, где папки — merkle-links.
- `Main.elm`: минимальный `Model` с `object : Object` (`data`, `links`), `modified_object`, `hash`, `data`, `headers`, `pure_data`; начальный hash `QmaHzKAq5XbJXbNS7PHwdHw35eU6fwHBmrC5eA5uSbdcyC`; операции `getObject`, `getPureData`, `setData`, редактирование data/ссылок. Это ещё не интерфейс таблиц, а proof-of-concept работы с IPFS-объектами.

## 3. `movefasta/elm-suz-dal` — Elm 0.18-прототип интерфейса

- `elm-package.json`: Elm 0.18, зависимости `elm-lang/html 2`, `elm-lang/http 1`, `remotedata`, `elm-dropzone`, `elm-mimetype`, `style-elements`, `json-decode-pipeline` и др.; summary: «elm emplementation of suz-dal network».
- `src/Models.elm`:
  - `Model = { hash, data, node : List Link, link, draft : List Link, raw_dag : WebData String, path : List Node, dropZone, files }`;
  - `Link = { name, size, cid, obj_type : Int, status : EntryStatus }`, `EntryStatus = Editing | Completed`;
  - `Node = (Name, Hash)`; `Object = { data : Data, links : List Link }`; `Data = String`, `Level = Int`.
- `src/Main.elm`: начальный hash `QmaaWo8DMGGkdVvMFz7Ld4DzdeyhRHNGy2aBpM7TcCKWLu`; при старте `lsObjects initModel.hash`; «Home» как корневая ссылка.
- `src/Commands.elm`:
  - IPFS API `http://localhost:5001/api/v0/` и gateway `http://localhost:8080/ipfs/`;
  - `dagGet` (`dag/get?arg=`), `previewGet`, `addText` (`add` multipart), `fileCat` (`cat`), `addFiles`, `patchObject`, `patchPath`, `lsObjects` (`ls`), `removeLink` (`object/patch/rm-link`), `addLink` (`object/patch/add-link`), `dagPut` (CBOR/PB), `FileGet`;
  - JSON-энкодеры/декодеры IPFS-объектов, файлов, ссылок; multipart загрузка файлов.
- `src/View.elm`:
  - панель управления: поле root hash, кнопки `dag-cbor put`, `dag get`, `dag-pb put`, `ls objects`, drag-and-drop зона;
  - хлебные крошки пути (`path`), список директорий (`obj_type == 1`) и файлов (`obj_type == 2`), предпросмотр изображений через `/ipfs/<cid>`, кнопка `cat_file`, редактирование имени ссылки по клику, удаление/добавление ссылок;
  - состояния `Editing`/`Completed`, цвета для файлов/директорий.
- Это прототип **файлового DAG-браузера**, а не полноценной табличной трактовочной сети: иерархия задаётся ссылками IPFS-объектов, содержимое ячеек — файлами/текстами; таблицы и «Кругозор» как UI ещё не реализованы.

## 4. `movefasta/suzdal` — приложение «Suzdal network file service» (Elm 0.19 + IPFS, 2019–2020)

### 4.1. Общее

- `README.md`: «Suzdal network file service»; установка через `npm install`, запуск `npm start`/`npm start --nodebug`; Elm 0.19.1; зависимости `elm-ui`, `elm-animator`, `elm-iso8601-date-strings`, `elm-rosetree` (деревья/zipper), `elm-json-decode-pipeline`, `elm-explorations/markdown`, `elm-mime`, `elm-human-readable-filesize` и др.
- `CHANGELOG.md` фиксирует версии 0.1.1 (2019-08) → 0.4.4 (2020-10-13): множественные репозитории, история коммитов в DAG, IPFS Files API, настройки в localStorage, анимации, древовидное и табличное представление, управление несохранёнными изменениями, проверка хешей/ссылок, цвета ячеек, горячие клавиши, загрузка дочерних узлов, уведомления, ссылка на IPFS Web UI и статистику пиров.
- `docs/REQUIREMENTS.md` (полный текст) задаёт требования к масштабируемости, распределённости, гибкости (составное хранилище из разных СУБД), кроссплатформенности (Qt/WxWidgets или веб-HTTP/2), поддержке таблиц трактовочной сети (спиральные, многогранниковые, хронологические, заглавный классификатор/кругозор), всех синтаксисов (речевой, образный, поминающий, переключающий, обрядовый, двигательный), MIME, простоте наполнения, коллективному управлению версиями (поиск версий, сравнение, слияние, генеалогическое древо, чат). В качестве хранилища обоснован IPFS (content addressing, DHT, Bitswap, go-ipfs/js-ipfs-api, IPLD, возможность строить реляционные/KV/графовые/столбцовые/блокчейн-хранилища поверх). Подробно описаны структура папок, объект IPFS, `ipfs add`/`pin`, доступ через `/ipns/<хеш>/...`, `object/data`, сравнение `object/diff` (с оговоркой: сравнивает ссылки, а не `data`).
- `docs/orgrepos_description.md` — описание разделов сервиса (Собрания, Тействия, Оснащение, Привержия, Торренты, Кругозор, События, Нормы, Стили, Средства, Опасности, Пропуска, нимбы). Это фактически **функциональная спецификация будущего интерфейса коллективной трактовочной сети**, большая часть которой ещё не реализована в коде.

### 4.2. Модель данных и репозитории

- `src/elm/Repo.elm`:
  - `Repo = { name, description, tree : Hash, location : List Int, icon : Maybe Hash, head : Maybe Hash, draft : Maybe (Tree Node), unsaved : Changes }`;
  - `Node = { id : Int, editing : Bool, name : String, cid : Hash, links : Hash, size : Int, description : String, color : Int, location : List Int, expanded : Bool }`;
  - `Commit = { author : Author, date : Time.Posix, message : String, parent : Maybe Hash, tree : Hash }`; `Author = { email, name }`;
  - `Changes = Dict (List Int) Node`; `Draft = Maybe (Tree Node)`; `NodeAction = Modified | Added | Deleted | Moved`.
  - **12 базовых репозиториев** (`defaultRepos`): `krugozor`, `stili`, `sobytiya`, `normy`, `teystviya`, `torrenty`, `osnascheniya`, `priverjiya`, `sredstva`, `sobraniya`, `opasnosti`, `propuska` — по одному на разделы, перечисленные в навигации `lmn.rs` (кроме «Тействий» — опечатка `teystviya`/«тействия»).
  - `template key`: `tree = "bafyreichkwxwfwt2mbsiesolneyiu7wei3d7loiaukltsmkwavrrobj2ie"` (общий начальный IPFS-хеш), `location = []`, `head = Nothing`, `draft = Nothing`, `unsaved = Dict.empty`.
- `src/elm/Content.elm`:
  - `Content = List Link`; `Link = { id, status : Status, name, cid, size, description, mimetype : Maybe Mime.MimeType }`;
  - `Status = Editing | Uploading Float | Completed | UploadingFail | Selected | Waiting | Changed | GotProgress`;
  - `uploadText` (multipart), `uploadFile` (File), `update` (DAG put), `fetch`/`fetchByCid`, `objectDecoder`/`objLinkDecoder`.
- `src/elm/Page/Repo.elm`:
  - дерево ячеек (`Tree`/`Tree.Zipper`) с фокусом, сворачиванием/разворачиванием, добавлением/удалением/перемещением ячеек, редактированием имени/описания/цвета (палитра цветов), изменением CID/ссылок, загрузкой файлов и текста, предпросмотром/скачиванием файлов, табличным представлением, отображением свойств ячейки, клавиатурными шорткатами, анимациями;
  - **история коммитов**: `fetchHistory`, `fetchCommit` (через `dagGet`), `createCommit` (`Repo.commitEncoder`: author, date, message, parent, tree), отображение журнала (автор, комментарий, адрес хранилища, дата, адрес предыдущего изменения), `Tree.Diff.diff` для сравнения деревьев/изменений;
  - **несохранённые изменения** и черновик, `Changes`/`NodeAction`; при сохранении — создание коммита и обновление `head`; переключение между репозиториями.
- `src/elm/Page/{Home,Welcome,Settings,Repo,NotFound,Blank}.elm`, `Route.elm`, `Session.elm`, `Api.elm` (`/api/v0` IPFS HTTP API, эндпоинты узла/пиров/статистики), `UI/*` — полноценное приложение с настройками, списком репозиториев, статистикой узла, локальным профилем и авторами.
- **Соответствие исходной концепции**: реализована только часть — **древовидные ячейки с именами, описаниями, цветом, CID, файлами и историей версий**; нет жёсткой структуры «этап/строение/уровень/спирогранник/цветик/таблица/строка/ячейка» (её заменяет произвольное дерево), нет многогранниковых/спиральных таблиц, нет синтаксических фильтров, нет слияния версий/чата, нет алгоритмического ядра. Это каркас для коллективного редактирования иерархического хранилища на IPFS.

## 5. Interpretation Network в Universo Platformo (2026, «версия 10» на `universo.pro`)

### 5.1. Снимок конфигурации

Файл `tools/fixtures/metahubs-interpretation-network-app-snapshot.json`:

- `kind: metahub_snapshot_bundle`, `bundleVersion: 1`, `exportedAt: 2026-11-06T00:32:26.878Z`, `snapshotHash: 8222028575732228c17984b15c39e4fd30643220a300afbbeaaeccb6ba0c5793`;
- `metahub`: `id 01a1ae45-627b-78f8-9bd3-61a2aa5d6be8`, name `Interpretation Network` / `Трактовочная сеть`, codename `InterpretationNetwork`, description: «Interpretation network configuration with Structures, Interpretations, typed Relations, Editor.js Materials, and matrix cell styling»;
- `snapshot`: `version: 1`, `versionEnvelope: {structureVersion: 0.1.0, templateVersion: null, snapshotFormatVersion: 1}`, `generatedAt: 2026-11-06T00:32:26.798Z`, `runtimePolicy: {workspaceMode: "required"}`;
- **13 сущностей** (entities): 7 объектов, 3 перечисления, 1 hub, 1 page, 1 set.

#### Перечисления (optionValues)

| Перечисление | Значения (RU) |
| --- | --- |
| **Main** | Активный (по умолчанию), Неактивный |
| **Contexts / Контексты** — «закрытый список контекстов, в которых может быть истолкована структура» | Наука, Образование, Право, Экономика, Программирование, Культура, Общее (по умолчанию) |
| **Relation Types / Типы связей** — «закрытый список типизированных видов связей» | `partOf` — Часть целого; `causes` — Причина; `causedBy` — Следствие; `analogue` — Аналог; `opposite` — Противоположность; `relatedProcess` — Связанный процесс |

#### Объекты и поля

| Объект | Назначение | Поля |
| --- | --- | --- |
| **Main** | основной объект для записей | `Title` (STRING, обязательное, локализуемое, max 255), `Description` (STRING, необязательное) |
| **Structures / Структуры** | словарь структур, допускающих множество трактовок в разных контекстах | `Name` (STRING, локализуемое, versioned, max 255), `Description` (STRING, локализуемое, versioned), `SystemKey` (STRING, max 64, скрытое server-owned поле для режима единственной системной структуры) |
| **Interpretations / Трактовки** | трактовка структуры в конкретном контексте; несёт таблицу ячеек со значением, цветом, границами | `Title` (STRING, локализуемое, versioned), `ParentStructure` (REF → Structures), `Context` (REF → Contexts), `InterpretationMatrix` (TABLE: `maxRows 5000`, `minRows 0`, `maxChildComponents 23`, `matrixUniqueCoordinates true`) |
| **Relations / Связи** | типизированное ребро между узлами (структуры, трактовки, ячейки) | `SourceLabel`, `SourceKind` (max 32), `SourceId` (max 64), `TargetLabel`, `TargetKind`, `TargetId`, `RelationType` (REF → RelationTypes), `Description` (все локализуемые/versioned, кроме Kind/Id) |
| **Materials / Материалы** | материалы Editor.js, привязанные к ячейкам матрицы трактовок; `Matrix.MaterialRef` задаёт необязательный основной материал | `Title`, `Description`, `Body` (JSON), `CellId` (STRING 64), `InterpretationId` (STRING 36), `TemplateOwnerId` (STRING 64); `runtime.menuVisibility: hidden`, `workspaceCopy: exclude`, `runtimeMutation: deny` |
| **Favorites / Избранное** | личные ссылки на ячейки матрицы трактовок, доступные только владельцу в его рабочем пространстве | `OwnerUserId`, `TargetInterpretationId`, `TargetCellId`; `runtimeRecordAccess: ownerOnly` по `OwnerUserId` |
| **Table Templates / Шаблоны таблиц** | создаваемые в рабочем пространстве переиспользуемые структуры таблиц/матриц | `Name`, `Description`, `MaterialPolicy` (STRING 32), `TemplateMatrix` (TABLE с теми же 23 дочерними полями, что и `InterpretationMatrix`) |

**23 дочерних поля матрицы** (у `InterpretationMatrix` и `TemplateMatrix`): `CellId` (стабильный UUID v7; используется связями и E2E-локаторами), `ParentCellId` (стабильный CellId родительской ячейки для иерархического режима), `ColKey`, `ColLabel` (локализуемое, versioned), `RowKey`, `RowLabel` (локализуемое, versioned), `CellValue` (локализуемое, versioned), `CellDescription` (локализуемое, versioned), `CellFillColor` (`hexColor`, `^#[0-9A-F]{6}$`, max 7), `TextColor`, `BorderTopColor`, `BorderRightColor`, `BorderBottomColor`, `BorderLeftColor`, `BorderTopWidth`/`Right`/`Bottom`/`Left` (STRING max 8), `BorderTopStyle`/`Right`/`Bottom`/`Left` (STRING max 16), `MaterialRef` (REF, server-owned).

#### Страница, набор, макеты, настройки

- **Page `Start`** (`codename: InterpretationNetworkIntro`, routeSegment `home`, icon `home`): блок Editor.js с текстом: EN «The interpretation network helps build a hierarchy of structures, cells, relations, and Editor.js materials for analyzing meanings across contexts», RU «Трактовочная сеть помогает создавать иерархию структур, ячеек, связей и материалов Editor.js для анализа смыслов в разных контекстах».
- **Set `Main`**: фиксированное значение `AppName` = «My Application» (STRING).
- **Layout `Main`** (`templateKey: dashboard`, default): левая зона — `workspaceSwitcher`, `menuWidget` (variant generated); верхняя — `appNavbar`, `header`, `languageSwitcher`, `colorModeSwitcher`.
- **Scoped layout `Structures workspace`** (`scopeEntityId` = Structures, `compositionMode: overlay`, `baseLayoutId` = Main): `objectBehavior.showCreateButton: false`; центральный виджет **`interpretationNetworkWorkspace`** с конфигурацией:
  - `matrixMode: "hierarchicalCells"`, `matrixField: "InterpretationMatrix"`, `structureMode: "multiple"`, `conceptCodename: "Structure"`, `conceptNameField: "Name"`, `conceptDescriptionField: "Description"`, `interpretationCodename: "Interpretation"`, `interpretationParentField: "ParentStructure"`, `interpretationTitleField: "Title"`, `relationCodename: "Relation"`, `materialCodename: "Material"`, `materialTitleField: "Title"`, `tableTemplateCodename: "TableTemplate"`, `tableTemplateMatrixField: "TemplateMatrix"`;
  - представления: `defaultMatrixView: "table"`, `allowedMatrixViews: ["table", "horizontalRows", "verticalTree"]`, `tableProjection: "hierarchicalPath"`, `hierarchyRowMode: "focusedPath"`, `showHierarchicalTableHeaders: false`, `showHierarchicalTableHeaderCard: true`, `colorBreadcrumbsByCell: true`, `breadcrumbDepth: {mode: "full"}`, `positionNumbering: {enabled: true, startIndex: 1, includeRoot: true}`;
  - шаблоны: `templatePanel: {showInMatrix: true, showInStructureList: true}`;
  - стили ячеек: `cellStylePolicy.editable` — fillColor, textColor, borderColor, borderStyle, borderWidth; `allowedColors` — `#000000`, `#FFFFFF`, `#E53935`, `#FB8C00`, `#FDD835`, `#43A047`, `#00897B`, `#1E88E5`, `#3949AB`, `#8E24AA`; `allowCustomColors: true`;
  - `splitPane: {enabled: true}`, `toolbarLayout: "horizontal"`, `showMatrixTreeTotalCells: true`, `allowNewAxesInCellDialog: false`.
- **Настройки** (12): `entity.object.allowComponentCopy=true`, `allowComponentDelete=true`, `allowDeleteLastDisplayComponent=false`; `general.codename*` (смешанные алфавиты запрещены, алфавит `en`, автоконвертация/реформат, стиль `pascal-case`); язык `system`, таймзона `UTC`; `system.templatePresetToggles`: hub=true, set=true, page=false, object=true, enumeration=true.

### 5.2. Runtime-модель и документация Universo Platformo

По документации `docs/en/interpretation-network/*` и `docs/en/architecture/interpretation-network-data-model.md`:

- **Structure / Interpretation / Matrix**:
  - Structure — словарь структур; в `structureMode: "singleSystem"` runtime создаёт/переиспользует одну скрытую системную структуру по `Structure.SystemKey`.
  - Interpretation — матрица структуры в конкретном контексте; матрица может быть **иерархической** (`hierarchicalCells`, корневая ячейка `Universe` / `Вселенная`, далее parent/child по `ParentCellId`) или **независимых строк** (`independentRows` с явными `RowLabel`/`ColLabel`).
  - Ячейка — плоские поля (без вложенного JSON): `RowLabel`/`ColLabel`, `CellValue`, `CellDescription`, `CellId` (UUID v7), `ParentCellId`, `RowKey`/`ColKey`, цвета заливки/текста/границ (6 hex-полей, проверка `^#[0-9A-F]{6}$`), ширины/стили границ, `MaterialRef`, скрытый `_tp_sort_order`; `Depth` вычисляется, не хранится.
  - Создание/перемещение ячеек — отдельные транзакционные aggregate-команды (проверка дублей CellId, пересечений осей, родителей, циклов; optimistic version / HTTP 409); generic-операции с TABLE-полями запрещены (`INTERPRETATION_NETWORK_MATRIX_AGGREGATE_COMMAND_REQUIRED`).
- **Relations**: типизированные рёбра между структурами/трактовками/ячейками; `RelationType` из закрытого перечня (`partOf`, `causes`, `causedBy`, `analogue`, `opposite`, `relatedProcess`).
- **Materials**: Editor.js-материалы; принадлежат паре `(InterpretationId, CellId)` (CellId уникален только внутри Interpretation); `Primary Material` — отдельная ссылка `MaterialRef` на ячейке; материалы не показываются как сырой JSON; права на запись/чтение scoped; шаблонные материалы имеют `InterpretationId: null`, `TemplateOwnerId` и при инстанцировании получают новый Interpretation ID.
- **Templates**: можно сохранить всю структуру (или выбранную ветвь в иерархическом режиме) как табличный шаблон, с материалами или без (`MaterialPolicy`); при инстанцировании создаются свежие CellId/RowKey/MaterialRef и копии материалов; поддерживается создание новой Structure или вставка шаблона под выбранную ячейку (в `multiple` режиме; в `singleSystem` создание новой Structure скрыто).
- **Favorites**: приватные ссылки владельца в текущем workspace; в публичном анонимном просмотре недоступны.
- **Публичный доступ**: опубликованное приложение может давать анонимный read-only просмотр Interpretation Network; сервер выбирает явно заданный public-entry Workspace или единственный активный shared Workspace; иначе — локализованное сообщение «нет рабочих пространств». Анонимный пользователь не может менять ячейки/материалы/шаблоны/избранное/настройки и не видит переключатель workspace.
- **Представления матрицы**: `table`, `horizontalRows`, `verticalTree` — альтернативные представления одной матрицы, не отдельные сущности; `verticalTree` требует `hierarchicalCells`; `table` и `horizontalRows` работают и с `independentRows`; минимум одно представление, дубликаты запрещены, default должен входить в allowed.
- **Table projection**: по умолчанию `hierarchicalPath` — путь выбранной ячейки становится кликабельными цветными хлебными крошками, сфокусированный родитель — контекстной карточкой, прямые дети — строками; `independentAxes` использует `RowLabel`/`ColLabel`; отсутствующее пересечение `(RowKey, ColKey)` — пустая ячейка, не создающая запись.
- **Настройки приложения**: `structureMode` (`multiple`/`singleSystem`), `allowedMatrixViews`, `defaultMatrixView`, `tableProjection`, `breadcrumbDepth`, `toolbarLayout`, `showHierarchicalTableHeaders`, `showHierarchicalTableHeaderCard`, `colorBreadcrumbsByCell`, `splitPane.enabled`; приложение может переопределять конфиг виджета (`_app_widgets.source_config`/`config`) с atomic reset к source; workspace-переопределений стилей нет, но `cellStylePolicy` target-aware (глобальный workspace или конкретный экземпляр виджета).
- **UI/контракт**: слева список структур; после открытия структуры — заголовок над двумя панелями; матрица в левой панели, материалы в правой; пользователи не видят UUID/JSON/имена полей; редактирование ячейки — диалог с именем строки/столбца/ячейки и многострочным описанием; цвета проверяются на контраст WCAG AA 4.5:1 (недоступные/битые значения рендерятся с fallback без изменения данных); границы по умолчанию со всех сторон, advanced — отдельно; выбранная ячейка/фокус имеют нецветовой сигнал.
- **Ограничения Stage 1 (явно указано в документации)**:
  - **No IPFS in Stage 1**;
  - нет `CellColor` как отдельной сущности; нет миграций БД/нового entity preset/бампа версии шаблона;
  - базовые примитивы шаблонов остаются основой; widget `interpretationNetworkWorkspace` композирует их;
  - валидация фикстур/E2E через сгенерированные снапшоты, минимальный локальный Supabase, контрактные проверки и браузерные доказательства для desktop/narrow в EN/RU.

### 5.3. Сопоставление старой и новой модели

| Аспект | `lmn.rs` / `suzdal` (2018–2020) | Interpretation Network (2026) |
| --- | --- | --- |
| Носитель | IPFS-объекты, MerkleDAG, content addressing | метахаб/приложение Universo Platformo, ref-хранилище, рабочие пространства; **IPFS в Stage 1 отсутствует** |
| Иерархия | жёсткая: этап/строение/уровень/спирогранник/спираль/таблица/строка/ячейка | обобщённая: Structure → Interpretation → Matrix (`ParentCellId` / `RowKey`/`ColKey`) |
| Таблицы | 20/52/124/92/136/196, спиральные/многогранниковые, цвета-категории | TABLE-поля с произвольной матрицей до 5000 строк и 23 полями; `TableTemplate` для переиспользования |
| Контекст | неявно (разные таблицы/уровни/синтаксисы) | явное перечисление `Contexts` (7 значений) + `Interpretation.Context` |
| Связи | ссылки-файлы/IPFS-ссылки; в теории — указатели/подцели | отдельный объект `Relation` с `Source/Target Kind/Id/Label` и `RelationType` (6 типов) |
| Материалы | файлы/тексты/конспекты в IPFS | Editor.js `Material`, привязанный к `(InterpretationId, CellId)`, `Primary Material` |
| Версионирование | IPFS CID + DAG коммитов (`suzdal`) | версии/снапшоты метахаба, optimistic locking, `versioned` поля; истории коммитов как UI нет |
| Пользователи/доступ | локальный профиль, IPFS-узел, sharing через `/ipns/` | workspace, роли, публичный read-only, приватные Favorites |
| Алгоритмическое ядро / «автоматическое мышление» | заявлено в текстах, кода нет | в Stage 1 не реализовано; есть граф структур/трактовок/связей/материалов |

## 6. Выводы по реализациям

- За 2018–2020 годы создан **работающий каркас** распределённого редактора иерархических ячеек с файлами и историей версий на IPFS, но без табличной математики Кругозора, без синтаксических слоёв, без массового сообщества и без алгоритмического ядра.
- В 2026 году проект возобновлён как **конфигурация/приложение Interpretation Network** в Universo Platformo: это современный MVP с богатой моделью данных (структуры, трактовки-матрицы, контексты, связи, материалы, шаблоны, публичный доступ) и с продуктовой проработкой UX/прав/контраста, но по-прежнему **без IPFS, без исходной жёсткой таблично-эволюционной онтологии и без заявленного ИИ-ядра**.
- Для OKSM важнее всего **абстракция «структура — контекстная трактовка — ячейка — материал — типизированная связь — шаблон»**, а не конкретная реализация таблиц; она может быть переиспользована как слой интерпретаций/доказательств/экспертных мнений поверх канонических сущностей OKSM (см. `07-oksm-preliminary-mapping.md`).
