# Айбол Казбаев

Системный инженер с опытом системного администрирования и тестирования программного обеспечения.
Разрабатываю и тестирую веб-, мобильные и бэкенд-приложения: у каждого проекта — свои автотесты, CI-пайплайн и документация.

[EN](README.en.md)

---

## Направления

- **Автоматизация тестирования** — UI (Selenium, Playwright, Appium), API (requests, Pydantic, Postman/Newman), контрактные тесты (OpenAPI, buf), отчёты Allure в GitHub Actions.
- **Качество бэкенда** — тесты на настоящем PostgreSQL: транзакции, одновременные запросы, состояния гонки, моки платёжных шлюзов, нагрузка k6.
- **Мобильное тестирование** — Android: E2E на Appium (UiAutomator2) и смоук на Maestro в CI на эмуляторе; поворот экрана, гибель процесса, обрыв сети во время оплаты, разрешения, TalkBack.
- **Распределённые системы** — gRPC, повторная доставка и идемпотентность в Kafka, transactional outbox, хаос-тесты, Kubernetes (kind).
- **Разработка** — SPA на React и TypeScript, PWA с синхронизацией через Supabase, Android-клиент на Kotlin и Jetpack Compose, бэкенд на FastAPI, Fastify и Go.
- **Инфраструктура и эксплуатация** — Linux, Docker, CI/CD в GitHub Actions, деплой на Vercel и Render, мониторинг доступности демо по расписанию, метрики Prometheus и Grafana.
- **Безопасность и доступность** — лимиты попыток, IDOR и подделка токенов, RLS в PostgreSQL, OWASP ZAP, CodeQL, axe, Lighthouse.
- **Данные и оценка AI** — SQL-проверки данных на дефекты, сверка балансов после нагрузки; сценарии на галлюцинации и prompt injection с quality gate перед релизом.

## Приложения и сервисы

| Проект | Описание | Стек |
| --- | --- | --- |
| [**kanFlow**](https://kanflow-app.vercel.app) | Личная платформа (PWA) из двух приложений: учёт доходов и расходов (счета и переводы, история операций, структура доходов и расходов) и список дел (входящие, сегодня, предстоящие, проекты и свои метки с фильтром, быстрое добавление с разбором срока, проекта и меток); синхронизация между устройствами, один владелец. Код закрыт. | React · TypeScript · Supabase · Vercel |
| [**kan**](https://kan-self.vercel.app) | Изучение английского на русском и казахском в виде игры: уровни A1–B2, 8 видов заданий, подготовка к IELTS, кабинет учителя; дипломный проект, пересобранный заново. Код закрыт. | FastAPI · React · TypeScript · PostgreSQL |
| [**aqsha**](https://github.com/A160LKN/aqsha) | Платёжные микросервисы, которые проводят перевод ровно один раз — при дублях событий, падениях и одновременных запросах. Outbox, DLQ, хаос-тест, k6 по gRPC. | Go · gRPC · Kafka · PostgreSQL · Kubernetes |
| [**birge**](https://github.com/A160LKN/birge) | Доска задач в реальном времени: WebSocket, рассылка через LISTEN/NOTIFY, очередь на `FOR UPDATE SKIP LOCKED`, оптимистическая блокировка; E2E сразу в двух браузерах. [Демо](https://birge-seven.vercel.app) | FastAPI · PostgreSQL · React · TypeScript |
| [**shop-api**](https://github.com/A160LKN/shop-api) · [**shop-web**](https://github.com/A160LKN/shop-web) | Бэкенд и витрина интернет-магазина с админкой: защита от продажи сверх остатка, мок платёжного шлюза, типы клиента из OpenAPI сверяются с работающим API. [Демо](https://shop-web-azure.vercel.app) | FastAPI · PostgreSQL · React · k6 |
| [**kassa-api**](https://github.com/A160LKN/kassa-api) | API продажи билетов: бронь мест без двойной продажи на уровне БД, заказы с Idempotency-Key, вебхуки оплаты с HMAC, property-based тесты. [Документация API](https://kassa-api-419n.onrender.com/docs) | Node.js · Fastify · Drizzle · Zod |
| [**duken-mobile**](https://github.com/A160LKN/duken-mobile) | Нативный Android-клиент для shop-api и мобильный QA к нему: поворот экрана, гибель процесса, обрыв сети во время оплаты, разрешения, TalkBack. | Kotlin · Compose · Appium · Maestro |
| [**ashen-lantern**](https://github.com/A160LKN/ashen-lantern) | Браузерная action-RPG с полным QA-циклом: тест-план, тест-кейсы, баг-репорты, JSON Schema сохранений, E2E в Chromium и Firefox. [Играть](https://a160lkn.github.io/ashen-lantern/) | Phaser 3 · TypeScript · Playwright |
| [**kvalimetr**](https://github.com/A160LKN/kvalimetr) | Тренажёр экзаменов в одном файле: более 700 вопросов, часть генерируется детерминированно из алгоритмов и SQL-логики; проверка базы вопросов в CI. [Открыть](https://a160lkn.github.io/kvalimetr/) | HTML · CSS · JavaScript |

## Автоматизация тестирования и QA

| Проект | Описание | Стек |
| --- | --- | --- |
| [**booker-api-tests**](https://github.com/A160LKN/booker-api-tests) | Тесты REST API публичного сервиса бронирования: CRUD, авторизация по токену, контракты на Pydantic, Postman/Newman в CI. [Allure-отчёт](https://a160lkn.github.io/booker-api-tests/) | Python · pytest · requests · Pydantic |
| [**taskflow-autotests**](https://github.com/A160LKN/taskflow-autotests) · [**TaskFlow**](https://github.com/A160LKN/TaskFlow) | UI-тесты с Page Object и трекер задач на чистом JavaScript, сделанный как объект для них. [Allure-отчёт](https://a160lkn.github.io/taskflow-autotests/) | Python · Selenium · pytest · Allure |
| [**saucedemo-autotests-java**](https://github.com/A160LKN/saucedemo-autotests-java) · [**python**](https://github.com/A160LKN/saucedemo-autotests-python) | Один набор UI-тестов на двух языках, Allure со скриншотом при падении. | Java · JUnit 5 · Python · pytest · Selenium |
| [**ai-eval-kit**](https://github.com/A160LKN/ai-eval-kit) | Проверочные сценарии для ассистента маркетплейса: выдуманные цены, prompt injection, неполные данные; сравнение версий и quality gate. | Python · pytest |
| [**sql-trainer**](https://github.com/A160LKN/sql-trainer) | 15 задач по SQL для тестировщиков с автоматической проверкой решений на учебной базе магазина. | SQL · SQLite · Python · pytest |

## Инструменты

**Тестирование:** pytest · Playwright · Selenium · Appium · Maestro · Vitest · Testing Library · MSW · Testify · JUnit 5 · fast-check · k6 · Postman/Newman · Allure · JSON Schema

**Качество и безопасность:** CodeQL · OWASP ZAP · axe · Lighthouse · Dependabot · pip-audit · npm audit · govulncheck

**Бэкенд и данные:** Python · FastAPI · Pydantic · Node.js · Fastify · Drizzle · Zod · Go · SQL · PostgreSQL · Kafka · gRPC

**Фронтенд и мобильная разработка:** TypeScript · React · Vite · TanStack Query · React Router · Tailwind CSS · Phaser · PWA · Kotlin · Jetpack Compose

**Инфраструктура и процессы:** Linux · Bash · Docker · Kubernetes · Prometheus · Grafana · GitHub Actions · Vercel · Render · Supabase · Git · Jira · Confluence

## Сотрудничество

Открыт к профессиональному общению, интересным проектам и обмену опытом в тестировании, разработке и эксплуатации систем.

[aibolkazbayev@gmail.com](mailto:aibolkazbayev@gmail.com) · [LinkedIn](https://www.linkedin.com/in/aibolkazbayev/)
