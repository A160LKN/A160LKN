# Aibol Kazbayev

Systems engineer with a background in system administration and software testing.
I build and test web, mobile and backend applications: every project ships with its own automated tests, CI pipeline and documentation.

[RU](README.md)

---

## Focus

- **Test automation** — UI (Selenium, Playwright, Appium), API (requests, Pydantic, Postman/Newman), contract tests (OpenAPI, buf), Allure reporting in GitHub Actions.
- **Backend quality** — tests against real PostgreSQL: transactions, concurrent requests, race conditions, mocked payment gateways, k6 load tests.
- **Mobile testing** — Android: Appium (UiAutomator2) E2E and Maestro smoke tests in CI on an emulator; screen rotation, process death, network loss during payment, permissions, TalkBack.
- **Distributed systems** — gRPC, Kafka redelivery and idempotency, transactional outbox, chaos tests, Kubernetes (kind).
- **Development** — React and TypeScript SPAs, a PWA synced through Supabase, an Android client in Kotlin and Jetpack Compose, backends in FastAPI, Fastify and Go.
- **Infrastructure and operations** — Linux, Docker, CI/CD in GitHub Actions, deployments to Vercel and Render, scheduled uptime checks of the demos, Prometheus and Grafana metrics.
- **Security and accessibility** — rate limiting, IDOR and token tampering, PostgreSQL RLS, OWASP ZAP, CodeQL, axe, Lighthouse.
- **Data and AI evaluation** — SQL checks for data defects, balance reconciliation after load tests; hallucination and prompt-injection scenarios with a release quality gate.

## Applications and services

| Project | Summary | Stack |
| --- | --- | --- |
| [**kanFlow**](https://kanflow-app.vercel.app) | Personal platform (PWA) with two apps: income and expense tracking (accounts and transfers, transaction history, income and expense structure) and a to-do list (inbox, today, upcoming, projects and custom tags with filtering, quick add that parses due date, project and tags); sync across devices, single owner. Code is private. | React · TypeScript · Supabase · Vercel |
| [**kan**](https://kan-self.vercel.app) | English learning in Russian and Kazakh as a game: levels A1–B2, 8 exercise types, IELTS preparation, a teacher dashboard; my diploma project rebuilt from scratch. Code is private. | FastAPI · React · TypeScript · PostgreSQL |
| [**aqsha**](https://github.com/A160LKN/aqsha) | Payment microservices that apply a transfer exactly once — under duplicate events, crashes and concurrent requests. Outbox, DLQ, chaos test, k6 over gRPC. | Go · gRPC · Kafka · PostgreSQL · Kubernetes |
| [**birge**](https://github.com/A160LKN/birge) | Real-time team board: WebSocket, LISTEN/NOTIFY fan-out, a job queue on `FOR UPDATE SKIP LOCKED`, optimistic locking; E2E in two browsers at once. [Live demo](https://birge-seven.vercel.app) | FastAPI · PostgreSQL · React · TypeScript |
| [**shop-api**](https://github.com/A160LKN/shop-api) · [**shop-web**](https://github.com/A160LKN/shop-web) | E-commerce backend and storefront with admin: oversell protection, payment-gateway mock, OpenAPI-generated client types checked against the live API. [Live demo](https://shop-web-azure.vercel.app) | FastAPI · PostgreSQL · React · k6 |
| [**kassa-api**](https://github.com/A160LKN/kassa-api) | Ticketing API: seat holds that rule out double sales at the database level, Idempotency-Key orders, HMAC-signed payment webhooks, property-based tests. [API docs](https://kassa-api-419n.onrender.com/docs) | Node.js · Fastify · Drizzle · Zod |
| [**duken-mobile**](https://github.com/A160LKN/duken-mobile) | Native Android client for shop-api and the mobile QA around it: rotation, process death, network loss during payment, permissions, TalkBack. | Kotlin · Compose · Appium · Maestro |
| [**ashen-lantern**](https://github.com/A160LKN/ashen-lantern) | Browser action-RPG with a full QA cycle: test plan, test cases, bug reports, JSON Schema for saves, E2E in Chromium and Firefox. [Play](https://a160lkn.github.io/ashen-lantern/) | Phaser 3 · TypeScript · Playwright |
| [**kvalimetr**](https://github.com/A160LKN/kvalimetr) | Single-file exam trainer: 700+ questions, part of them generated deterministically from algorithms and SQL logic; question-bank validation in CI. [Open](https://a160lkn.github.io/kvalimetr/) | HTML · CSS · JavaScript |

## Test automation and QA

| Project | Summary | Stack |
| --- | --- | --- |
| [**booker-api-tests**](https://github.com/A160LKN/booker-api-tests) | REST API tests for a public booking service: CRUD, token auth, Pydantic contracts, Postman/Newman in CI. [Allure report](https://a160lkn.github.io/booker-api-tests/) | Python · pytest · requests · Pydantic |
| [**taskflow-autotests**](https://github.com/A160LKN/taskflow-autotests) · [**TaskFlow**](https://github.com/A160LKN/TaskFlow) | Page Object UI suite and the vanilla JS task tracker built as its test target. [Allure report](https://a160lkn.github.io/taskflow-autotests/) | Python · Selenium · pytest · Allure |
| [**saucedemo-autotests-java**](https://github.com/A160LKN/saucedemo-autotests-java) · [**python**](https://github.com/A160LKN/saucedemo-autotests-python) | The same UI suite in two languages, Allure with a screenshot on failure. | Java · JUnit 5 · Python · pytest · Selenium |
| [**ai-eval-kit**](https://github.com/A160LKN/ai-eval-kit) | Evaluation scenarios for a marketplace assistant: invented prices, prompt injection, incomplete data; version comparison and a quality gate. | Python · pytest |
| [**sql-trainer**](https://github.com/A160LKN/sql-trainer) | 15 SQL exercises for testers, automatically checked against a sample shop database. | SQL · SQLite · Python · pytest |

## Toolbox

**Testing:** pytest · Playwright · Selenium · Appium · Maestro · Vitest · Testing Library · MSW · Testify · JUnit 5 · fast-check · k6 · Postman/Newman · Allure · JSON Schema

**Quality & security:** CodeQL · OWASP ZAP · axe · Lighthouse · Dependabot · pip-audit · npm audit · govulncheck

**Backend & data:** Python · FastAPI · Pydantic · Node.js · Fastify · Drizzle · Zod · Go · SQL · PostgreSQL · Kafka · gRPC

**Frontend & mobile:** TypeScript · React · Vite · TanStack Query · React Router · Tailwind CSS · Phaser · PWA · Kotlin · Jetpack Compose

**Infrastructure & process:** Linux · Bash · Docker · Kubernetes · Prometheus · Grafana · GitHub Actions · Vercel · Render · Supabase · Git · Jira · Confluence

## Get in touch

Open to professional conversations, interesting projects and sharing experience in testing, software development and systems operations.

[aibolkazbayev@gmail.com](mailto:aibolkazbayev@gmail.com) · [LinkedIn](https://www.linkedin.com/in/aibolkazbayev/)
