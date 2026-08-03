# Тестовое задание BA + SA аналитика

**Кандидат:** Виктор Давлетшин  
**Состав решения:** BPMN 2.0, User Story и Use Cases, REST API/OpenAPI, алгоритм регистрации пользователя.

Репозиторий содержит полное решение трёх задач тестового задания. Все допущения и вопросы к постановке вынесены явно: факты из задания не подменяются выдуманными бизнес-правилами.

## Навигация

| Задача | Результат |
|---|---|
| 1. Выдача IT-оборудования | [Описание и вопросы](docs/task-1-bpmn.md) · [BPMN 2.0 XML](diagrams/task1-equipment-issuance.bpmn) · [SVG-превью](diagrams/task1-equipment-issuance.svg) |
| 2. Публикация товара | [User Story, требования и Use Cases](docs/task-2-product-publication.md) · [Use Case диаграмма](diagrams/task2-product-publication-use-cases.svg) · [Диаграмма процесса](diagrams/task2-product-publication-flow.svg) |
| 3. Регистрация пользователя | [Спецификация API и алгоритм](docs/task-3-registration-api.md) · [OpenAPI 3.0.3](openapi/user-registration.yaml) · [Алгоритм](diagrams/task3-registration-algorithm.svg) |
| Подготовка к интервью | [Ключевые решения и возможные вопросы](docs/interview-notes.md) |

## Диаграммы

### Задача 1 — выдача IT-оборудования

![BPMN preview](diagrams/task1-equipment-issuance.svg)

> Файл `.bpmn` является основным артефактом BPMN 2.0. SVG используется как читаемое превью в GitHub.

### Задача 2 — публикация товара

![Use Case diagram](diagrams/task2-product-publication-use-cases.svg)

![Publication flow](diagrams/task2-product-publication-flow.svg)

### Задача 3 — регистрация пользователя

![Registration backend algorithm](diagrams/task3-registration-algorithm.svg)

## Ключевые решения

1. В задаче 1 детальное описание говорит, что пользователь обращается по почте или телефону, а заявку в Системе №1 создаёт первая линия. Именно этот вариант отражён в модели. Противоречие с первой фразой задания вынесено в вопросы.
2. В задаче 2 обязательные бизнес-поля товара в исходной постановке не перечислены. Поэтому минимальный состав карточки обозначен как **допущение**, которое требуется подтвердить у Product Owner.
3. В задаче 3 API основан на фактически показанных полях интерфейса: `firstName`, `lastName`, `username`, `password`, `recaptchaToken`. Email в форме отсутствует и в контракт не добавлен.
4. Уникальность username обеспечивается не только предварительной проверкой, но и уникальным индексом в БД — это закрывает race condition при параллельных запросах.
5. Пароль не хранится и не возвращается в открытом виде; перед записью используется Argon2id с уникальной солью.

## Проверка проекта

```bash
python -m pip install -r requirements.txt
python scripts/validate.py
```

Скрипт проверяет:

- синтаксис OpenAPI YAML;
- наличие основных разделов OpenAPI;
- разрешимость локальных `$ref`;
- корректность XML BPMN;
- существование всех ключевых файлов проекта.

## Перегенерация SVG

Для исходников Graphviz требуется установленная команда `dot`:

```bash
bash scripts/render-diagrams.sh
```

## Структура

```text
.
├── README.md
├── docs/
│   ├── task-1-bpmn.md
│   ├── task-2-product-publication.md
│   ├── task-3-registration-api.md
│   └── interview-notes.md
├── diagrams/
│   ├── task1-equipment-issuance.bpmn
│   ├── task1-equipment-issuance.svg
│   ├── task2-product-publication-use-cases.svg
│   ├── task2-product-publication-flow.svg
│   ├── task3-registration-algorithm.svg
│   └── source/*.dot
├── openapi/user-registration.yaml
├── examples/*.json
├── scripts/
│   ├── render-diagrams.sh
│   └── validate.py
└── .github/workflows/validate.yml
```
