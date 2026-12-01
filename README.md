# Айбол Казбаев

QA-инженер: тестирование, разработка программного обеспечения, автоматизация тестирования и проверка данных — веб, мобильные приложения, бэкенд, микросервисы и игры.
У каждого проекта здесь свой набор тестов, CI-пайплайн и тестовая документация.

[aibolkazbayev@gmail.com](mailto:aibolkazbayev@gmail.com) · [LinkedIn](https://www.linkedin.com/in/aibolkazbayev/) · [EN](README.en.md)

---

## Направления

- **Автоматизация тестирования** — UI (Selenium, Playwright, Appium), API (requests, Pydantic, Postman/Newman), контрактные тесты (OpenAPI, buf), отчёты Allure в GitHub Actions.
- **Качество бэкенда** — тестирование на настоящем PostgreSQL: транзакции, одновременные запросы, состояния гонки, моки платёжных шлюзов, нагрузочные тесты k6.
- **Данные и аналитика** — SQL-проверки данных на дефекты (дубли, записи без связей, нулевые цены); сверка склада и балансов после нагрузочных тестов, которая нашла гонку на складе в shop-api; API сводки продаж с дашбордом в админке; метрики Prometheus и Grafana.
- **Мобильное тестирование** — Android: E2E на Appium (UiAutomator2) и смоук на Maestro в CI на эмуляторе; поворот экрана, гибель процесса в фоне, обрыв сети во время оплаты, разрешения Android 13+, TalkBack и крупный шрифт.
- **Распределённые системы** — gRPC, повторная доставка и идемпотентность в Kafka, transactional outbox, хаос-тесты, Kubernetes (kind).
- **Безопасность и доступность** — лимиты попыток, IDOR и подделка токенов, OWASP ZAP, CodeQL, axe, Lighthouse.
- **Тестирование игр** — тест-планы, чек-листы и баг-репорты с причиной дефекта; E2E-тесты canvas-игры через специальный тестовый API.
- **Разработка** — фронтенд: SPA на React и TypeScript (Vite, TanStack Query, React Router, Tailwind CSS), типизированный клиент из OpenAPI, PWA с синхронизацией через Supabase, браузерная игра на Phaser, адаптивная вёрстка и доступность; Android-клиент на Kotlin и Jetpack Compose; бэкенд на FastAPI, Fastify и Go — те же проекты, что я тестирую.
- **Оценка AI** — сценарии на галлюцинации, prompt injection и стабильность ответов с quality gate перед релизом.

## Избранные проекты

| Проект | Описание | Стек |
| --- | --- | --- |
| [**aqsha**](https://github.com/A160LKN/aqsha) | Платёжные микросервисы, которые доказывают, что перевод проводится ровно один раз — при дублях событий, падениях и одновременных запросах. Outbox, DLQ, хаос-тест, k6 по gRPC. | Go · gRPC · Kafka · PostgreSQL · Kubernetes |
| [**birge**](https://github.com/A160LKN/birge) | Доска задач в реальном времени: обновления по WebSocket, рассылка через LISTEN/NOTIFY, очередь задач на `FOR UPDATE SKIP LOCKED`, оптимистическая блокировка. E2E сразу в двух браузерах. [Демо](https://birge-seven.vercel.app) | FastAPI · PostgreSQL · React · TypeScript |
| [**shop-api**](https://github.com/A160LKN/shop-api) · [**shop-web**](https://github.com/A160LKN/shop-web) | Бэкенд и витрина интернет-магазина с админкой. Защита от продажи сверх остатка при одновременных заказах, мок платёжного шлюза, типы клиента из OpenAPI сверяются с работающим API в CI. [Демо](https://shop-web-azure.vercel.app) | FastAPI · PostgreSQL · React · k6 |
| [**kassa-api**](https://github.com/A160LKN/kassa-api) | API продажи билетов: бронь мест, исключающая двойную продажу на уровне базы данных, заказы с Idempotency-Key, платёжные вебхуки с подписью HMAC, property-based тесты. [Документация API](https://kassa-api-419n.onrender.com/docs) | Node.js · Fastify · Drizzle · Zod |
| [**duken-mobile**](https://github.com/A160LKN/duken-mobile) | Нативный Android-клиент для shop-api и мобильный QA к нему: поворот экрана, гибель процесса, обрыв сети во время оплаты, разрешения, TalkBack. | Kotlin · Compose · Appium · Maestro |
| [**ashen-lantern**](https://github.com/A160LKN/ashen-lantern) | Браузерная action-RPG с полным QA-циклом: тест-план, тест-кейсы, баг-репорты, JSON Schema для сохранений, E2E на Playwright в Chromium и Firefox. [Играть](https://a160lkn.github.io/ashen-lantern/) | Phaser 3 · TypeScript · Vitest · Playwright |
| [**ai-eval-kit**](https://github.com/A160LKN/ai-eval-kit) | Проверочные сценарии для ассистента маркетплейса: выдуманные цены, prompt injection, неполные данные; сравнение версий и quality gate. | Python · pytest |

## Автоматизация тестирования

| Проект | Описание |
| --- | --- |
| [booker-api-tests](https://github.com/A160LKN/booker-api-tests) | Тесты REST API публичного сервиса бронирования: CRUD, авторизация по токену, контракты на Pydantic, Postman/Newman в CI. [Allure-отчёт](https://a160lkn.github.io/booker-api-tests/) |
| [taskflow-autotests](https://github.com/A160LKN/taskflow-autotests) | UI-тесты на Selenium и pytest с Page Object для [TaskFlow](https://github.com/A160LKN/TaskFlow). [Allure-отчёт](https://a160lkn.github.io/taskflow-autotests/) |
| [saucedemo-autotests-java](https://github.com/A160LKN/saucedemo-autotests-java) · [python](https://github.com/A160LKN/saucedemo-autotests-python) | Один набор UI-тестов на двух языках: JUnit 5 и pytest, Allure со скриншотом при падении. |

## Приложения и практика

| Проект | Описание |
| --- | --- |
| [kanFlow](https://kanflow-app.vercel.app) | Личное приложение для учёта финансов (PWA): счета и переводы между ними, история операций, бюджет, регулярные платежи, цели накоплений, ежемесячный отчёт и аналитика с рекомендациями из фактических данных; синхронизация между устройствами в реальном времени, вход только для владельца. React, TypeScript, Supabase (Postgres + RLS), Vercel. 90 юнит- и 40 E2E-тестов, проверка доступности WCAG 2.2 AA через axe. Код закрыт. |
| [kan](https://kan-self.vercel.app) | Изучение английского на русском и казахском в виде игры — моя дипломная работа, пересобранная заново: уровни A1–B2, 8 видов заданий, подготовка к IELTS (пробные экзамены, оценка Writing), кабинет учителя, установка на телефон (PWA). FastAPI, React, PostgreSQL. Код закрыт до коммерческого запуска. |
| [kvalimetr](https://github.com/A160LKN/kvalimetr) | Тренажёр экзаменов в одном файле: более 700 вопросов, часть из них детерминированно генерируется из алгоритмов и SQL-логики; проверка базы вопросов в CI. [Демо](https://a160lkn.github.io/kvalimetr/) |
| [TaskFlow](https://github.com/A160LKN/TaskFlow) | Трекер задач на чистом JavaScript, сделанный как объект для автотестов, с атрибутами `data-testid`. [Демо](https://a160lkn.github.io/TaskFlow/) |
| [sql-trainer](https://github.com/A160LKN/sql-trainer) | 15 задач по SQL для тестировщиков с автоматической проверкой. |

## Инструменты

**Тестирование:** pytest · Playwright · Selenium · Appium · Maestro · Vitest · Testing Library · MSW · Testify · JUnit 5 · fast-check · k6 · Postman/Newman · Allure · JSON Schema

**Качество и безопасность:** CodeQL · OWASP ZAP · axe · Lighthouse · Dependabot · pip-audit · npm audit · govulncheck

**Бэкенд и данные:** Python · FastAPI · Pydantic · Node.js · Fastify · Drizzle · Zod · Go · SQL · PostgreSQL · Kafka · gRPC · Docker · Kubernetes · Prometheus · Grafana

**Фронтенд:** TypeScript · React · Vite · TanStack Query · React Router · Tailwind CSS · Phaser · PWA · HTML/CSS

**Мобильная разработка:** Kotlin · Jetpack Compose · Android SDK

**Процессы и инфраструктура:** Jira · Confluence · Git · GitHub Actions · Linux · Supabase · Vercel · Render
