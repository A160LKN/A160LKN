# Aibol Kazbayev

QA engineer working across testing, software development, test automation and data checks: web, mobile, backend, microservices and games.
Every project here ships with its own test suite, CI pipeline and test documentation.

[aibolkazbayev@gmail.com](mailto:aibolkazbayev@gmail.com) · [LinkedIn](https://www.linkedin.com/in/aibolkazbayev/) · [RU](README.md)

---

## Focus

- **Test automation** — UI (Selenium, Playwright, Appium), API (requests, Pydantic, Postman/Newman), contract tests (OpenAPI, buf), Allure reporting in GitHub Actions.
- **Backend quality** — testing against real PostgreSQL: transactions, concurrent requests, race conditions, mocked payment gateways, k6 load tests.
- **Data and analytics** — SQL checks for data defects (duplicates, orphaned records, zero prices); reconciling stock and balances after load tests, which caught a stock race in shop-api; a sales summary API with an admin dashboard; Prometheus and Grafana metrics.
- **Mobile testing** — Android: Appium (UiAutomator2) E2E and Maestro smoke tests in CI on an emulator; screen rotation, process death, network loss during payment, Android 13+ permissions, TalkBack and large fonts.
- **Distributed systems** — gRPC, Kafka redelivery and idempotency, transactional outbox, chaos tests, Kubernetes (kind).
- **Security and accessibility** — rate limiting, IDOR and token tampering, OWASP ZAP, CodeQL, axe, Lighthouse.
- **Game QA** — test plans, checklists and bug reports with root cause; E2E tests of a canvas game through a dedicated test API.
- **Development** — frontend: React and TypeScript SPAs (Vite, TanStack Query, React Router, Tailwind CSS), an OpenAPI-typed client, a PWA synced through Supabase, a Phaser browser game, responsive and accessible UI; an Android client in Kotlin and Jetpack Compose; backends in FastAPI, Fastify and Go — the same projects I test.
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
| [kanFlow](https://kanflow-app.vercel.app) | Personal finance app (PWA): accounts and transfers between them, transaction history, budgets, recurring payments, savings goals, a monthly report and analytics with recommendations drawn from actual data; real-time sync across devices, owner-only sign-in. React, TypeScript, Supabase (Postgres + RLS), Vercel. 90 unit and 40 E2E tests, WCAG 2.2 AA checks with axe. Code is private. |
| [kan](https://kan-self.vercel.app) | English learning in Russian and Kazakh as a game — my diploma project rebuilt from scratch: levels A1–B2, 8 exercise types, IELTS preparation (mock exams, Writing scoring), a teacher dashboard, installable on phones (PWA). FastAPI, React, PostgreSQL. Code is private ahead of a commercial launch. |
| [kvalimetr](https://github.com/A160LKN/kvalimetr) | Single-file exam trainer: 700+ questions, part of them generated deterministically from algorithms and SQL logic; question-bank validation in CI. [Demo](https://a160lkn.github.io/kvalimetr/) |
| [TaskFlow](https://github.com/A160LKN/TaskFlow) | Vanilla JS task tracker built as a test target, with `data-testid` hooks. [Demo](https://a160lkn.github.io/TaskFlow/) |
| [sql-trainer](https://github.com/A160LKN/sql-trainer) | 15 SQL exercises for testers with automatic checking. |

## Toolbox

**Testing:** pytest · Playwright · Selenium · Appium · Maestro · Vitest · Testing Library · MSW · Testify · JUnit 5 · fast-check · k6 · Postman/Newman · Allure · JSON Schema

**Quality & security:** CodeQL · OWASP ZAP · axe · Lighthouse · Dependabot · pip-audit · npm audit · govulncheck

**Backend & data:** Python · FastAPI · Pydantic · Node.js · Fastify · Drizzle · Zod · Go · SQL · PostgreSQL · Kafka · gRPC · Docker · Kubernetes · Prometheus · Grafana

**Frontend:** TypeScript · React · Vite · TanStack Query · React Router · Tailwind CSS · Phaser · PWA · HTML/CSS

**Mobile development:** Kotlin · Jetpack Compose · Android SDK

**Process & infrastructure:** Jira · Confluence · Git · GitHub Actions · Linux · Supabase · Vercel · Render
