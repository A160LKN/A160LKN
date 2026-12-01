# Aibol Kazbayev

QA engineer working across testing, software development, test automation and data checks: web, mobile, backend, microservices and games.
Every project here ships with its own test suite, CI pipeline and test documentation.
Astana, Kazakhstan.

[aibolkazbayev@gmail.com](mailto:aibolkazbayev@gmail.com) · [LinkedIn](https://www.linkedin.com/in/aibolkazbayev/) · [Русский](README.md) · **English**

---

## Focus

- **Test automation** — UI (Selenium, Playwright, Appium), API (requests, Pydantic, Postman/Newman), contract tests (OpenAPI, buf), Allure reporting in GitHub Actions.
- **Backend quality** — testing against real PostgreSQL: transactions, concurrent requests, race conditions, mocked payment gateways, k6 load tests.
- **Data and analytics** — SQL checks for data defects (duplicates, orphaned records, zero prices); reconciling stock and balances after load tests, which caught a stock race in shop-api; a sales summary API with an admin dashboard; Prometheus and Grafana metrics.
- **Distributed systems** — gRPC, Kafka redelivery and idempotency, transactional outbox, chaos tests, Kubernetes (kind).
- **Security and accessibility** — rate limiting, IDOR and token tampering, OWASP ZAP, CodeQL, axe, Lighthouse.
- **Game QA** — test plans, checklists and bug reports with root cause; E2E tests of a canvas game through a dedicated test API.
- **AI evaluation** — hallucination, prompt-injection and stability scenarios with a release quality gate.

## Selected work

| Project | Summary | Stack |
| --- | --- | --- |
| [**aqsha**](https://github.com/A160LKN/aqsha) | Payment microservices that prove a transfer is applied exactly once — under duplicate events, crashes and concurrent requests. Outbox, DLQ, chaos test, k6 over gRPC. | Go · gRPC · Kafka · PostgreSQL · Kubernetes |
| [**birge**](https://github.com/A160LKN/birge) | Real-time team board: WebSocket updates, LISTEN/NOTIFY fan-out, a job queue on `FOR UPDATE SKIP LOCKED`, optimistic locking. E2E in two browsers at once. [Live demo](https://birge-seven.vercel.app) | FastAPI · PostgreSQL · React · TypeScript |
| [**shop-api**](https://github.com/A160LKN/shop-api) · [**shop-web**](https://github.com/A160LKN/shop-web) | E-commerce backend and storefront with admin. Oversell protection under concurrency, payment-gateway mock, OpenAPI-generated client types checked against the live API in CI. [Live demo](https://shop-web-azure.vercel.app) | FastAPI · PostgreSQL · React · k6 |
| [**kassa-api**](https://github.com/A160LKN/kassa-api) | Ticketing API: seat holds that rule out double sales at the database level, Idempotency-Key orders, HMAC-signed payment webhooks, property-based tests. [API docs](https://kassa-api-419n.onrender.com/docs) | Node.js · Fastify · Drizzle · Zod |
| [**duken-mobile**](https://github.com/A160LKN/duken-mobile) | Native Android client for shop-api and the mobile QA around it: rotation, process death, network loss during payment, permissions, TalkBack. | Kotlin · Compose · Appium · Maestro |
| [**ashen-lantern**](https://github.com/A160LKN/ashen-lantern) | Browser action-RPG with a full QA cycle: test plan, test cases, bug reports, JSON Schema for saves, Playwright E2E in Chromium and Firefox. [Play](https://a160lkn.github.io/ashen-lantern/) | Phaser 3 · TypeScript · Vitest · Playwright |
| [**ai-eval-kit**](https://github.com/A160LKN/ai-eval-kit) | Evaluation scenarios for a marketplace assistant: invented prices, prompt injection, incomplete data; version comparison and a quality gate. | Python · pytest |

## Test automation

| Project | Summary |
| --- | --- |
| [booker-api-tests](https://github.com/A160LKN/booker-api-tests) | REST API tests for a public booking service: CRUD, token auth, Pydantic contracts, Postman/Newman in CI. [Allure report](https://a160lkn.github.io/booker-api-tests/) |
| [taskflow-autotests](https://github.com/A160LKN/taskflow-autotests) | Selenium + pytest UI suite with Page Object for [TaskFlow](https://github.com/A160LKN/TaskFlow). [Allure report](https://a160lkn.github.io/taskflow-autotests/) |
| [saucedemo-autotests-java](https://github.com/A160LKN/saucedemo-autotests-java) · [python](https://github.com/A160LKN/saucedemo-autotests-python) | The same UI suite in two languages: JUnit 5 and pytest, Allure with a screenshot on failure. |

## Applications and practice

| Project | Summary |
| --- | --- |
| kanFlow | Personal finance app (PWA): accounts, budgets, recurring payments, savings goals and analytics; data on the server with real-time sync across devices, owner-only sign-in. React, Supabase (Postgres + RLS), Vercel. 85 unit and 35 E2E tests, WCAG 2.2 AA checks with axe. Code is private. [Open](https://kanflow-app.vercel.app) |
| [kvalimetr](https://github.com/A160LKN/kvalimetr) | Single-file exam trainer: 700+ questions, part of them generated deterministically from algorithms and SQL logic; question-bank validation in CI. [Demo](https://a160lkn.github.io/kvalimetr/) |
| [TaskFlow](https://github.com/A160LKN/TaskFlow) | Vanilla JS task tracker built as a test target, with `data-testid` hooks. [Demo](https://a160lkn.github.io/TaskFlow/) |
| [sql-trainer](https://github.com/A160LKN/sql-trainer) | 15 SQL exercises for testers with automatic checking. |

**kan** — a language-learning platform (FastAPI, React) rebuilt from my diploma project; the code is private ahead of a commercial launch. [Live](https://kan-self.vercel.app)

## Toolbox

**Testing** pytest · Playwright · Selenium · Appium · Vitest · Testify · JUnit 5 · k6 · Postman · Allure · JSON Schema

**Quality & security** CodeQL · OWASP ZAP · axe · Lighthouse · Dependabot · pip-audit · npm audit · govulncheck

**Backend & data** Python · FastAPI · Node.js · Go · SQL · PostgreSQL · Kafka · gRPC · Docker · Kubernetes · Prometheus · Grafana

**Frontend** TypeScript · React · Vite · Phaser · HTML/CSS

**Process** Jira · Confluence · Git · GitHub Actions · Linux
