# Айбол Казбаев

QA-инженер: тестирование, разработка программного обеспечения, автоматизация тестирования и проверка данных — веб, мобильные приложения, бэкенд, микросервисы и игры.
У каждого проекта здесь свой набор тестов, CI-пайплайн и тестовая документация.
Астана, Казахстан.

[aibolkazbayev@gmail.com](mailto:aibolkazbayev@gmail.com) · [LinkedIn](https://www.linkedin.com/in/aibolkazbayev/) · **Русский** · [English](README.en.md)

---

## Направления

- **Автоматизация тестирования** — UI (Selenium, Playwright, Appium), API (requests, Pydantic, Postman/Newman), контрактные тесты (OpenAPI, buf), отчёты Allure в GitHub Actions.
- **Качество бэкенда** — тестирование на настоящем PostgreSQL: транзакции, одновременные запросы, состояния гонки, моки платёжных шлюзов, нагрузочные тесты k6.
- **Данные и аналитика** — SQL-проверки данных на дефекты (дубли, записи без связей, нулевые цены); сверка склада и балансов после нагрузочных тестов, которая нашла гонку на складе в shop-api; API сводки продаж с дашбордом в админке; метрики Prometheus и Grafana.
- **Распределённые системы** — gRPC, повторная доставка и идемпотентность в Kafka, transactional outbox, хаос-тесты, Kubernetes (kind).
- **Безопасность и доступность** — лимиты попыток, IDOR и подделка токенов, OWASP ZAP, CodeQL, axe, Lighthouse.
- **Тестирование игр** — тест-планы, чек-листы и баг-репорты с причиной дефекта; E2E-тесты canvas-игры через специальный тестовый API.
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
| kanFlow | Личное приложение для учёта финансов (PWA): счета, бюджеты, регулярные платежи, цели накоплений и аналитика; данные на сервере с синхронизацией между устройствами в реальном времени, вход только для владельца. React, Supabase (Postgres + RLS), Vercel. 85 юнит- и 35 E2E-тестов, проверка доступности WCAG 2.2 AA через axe. Код закрыт. [Открыть](https://kanflow-app.vercel.app) |
| [kvalimetr](https://github.com/A160LKN/kvalimetr) | Тренажёр экзаменов в одном файле: более 700 вопросов, часть из них детерминированно генерируется из алгоритмов и SQL-логики; проверка базы вопросов в CI. [Демо](https://a160lkn.github.io/kvalimetr/) |
| [TaskFlow](https://github.com/A160LKN/TaskFlow) | Трекер задач на чистом JavaScript, сделанный как объект для автотестов, с атрибутами `data-testid`. [Демо](https://a160lkn.github.io/TaskFlow/) |
| [sql-trainer](https://github.com/A160LKN/sql-trainer) | 15 задач по SQL для тестировщиков с автоматической проверкой. |

**kan** — платформа для изучения языков (FastAPI, React), заново собранная из моего дипломного проекта; код закрыт до коммерческого запуска. [Онлайн](https://kan-self.vercel.app)

## Инструменты

**Тестирование** pytest · Playwright · Selenium · Appium · Vitest · Testify · JUnit 5 · k6 · Postman · Allure · JSON Schema

**Качество и безопасность** CodeQL · OWASP ZAP · axe · Lighthouse · Dependabot · pip-audit · npm audit · govulncheck

**Бэкенд и данные** Python · FastAPI · Node.js · Go · SQL · PostgreSQL · Kafka · gRPC · Docker · Kubernetes · Prometheus · Grafana

**Фронтенд** TypeScript · React · Vite · Phaser · HTML/CSS

**Процессы** Jira · Confluence · Git · GitHub Actions · Linux
