# Айбол Казбаев

Системный инженер с опытом системного администрирования и тестирования программного обеспечения.
Разрабатываю и тестирую веб-, мобильные и бэкенд-приложения. У проектов есть автотесты, CI и документация.

[EN](README.en.md)

## Проекты

| Проект | Тип | Что делает | Технологии |
| --- | --- | --- | --- |
| [**ai-eval-kit**](https://github.com/A160LKN/ai-eval-kit) | Тесты | Проверяет ответы ассистента маркетплейса: выдуманные цены, prompt injection, неполные данные. Сравнивает версии и не пропускает релиз с ошибками. | Python · pytest |
| [**aqsha**](https://github.com/A160LKN/aqsha) | Сервис | Платёжные микросервисы: перевод проходит ровно один раз даже при дублях событий, падениях и одновременных запросах. | Go · gRPC · Kafka · PostgreSQL · Kubernetes |
| [**ashen-lantern**](https://github.com/A160LKN/ashen-lantern) | Игра | Браузерная action-RPG с полным циклом QA: тест-план, тест-кейсы, баг-репорты, E2E в Chromium и Firefox. [Играть](https://a160lkn.github.io/ashen-lantern/) | TypeScript · Phaser · Playwright |
| [**birge**](https://github.com/A160LKN/birge) | Веб-приложение | Командная доска задач в реальном времени: изменения сразу видны всем, одновременные правки не теряются. [Демо](https://birge-seven.vercel.app) | FastAPI · PostgreSQL · WebSocket · React |
| [**booker-api-tests**](https://github.com/A160LKN/booker-api-tests) | Тесты | Автотесты REST API бронирования: CRUD, авторизация, контракты ответов. [Отчёт Allure](https://a160lkn.github.io/booker-api-tests/) | Python · pytest · Pydantic · Postman |
| [**duken-mobile**](https://github.com/A160LKN/duken-mobile) | Android | Клиент магазина shop-api и мобильные тесты к нему: поворот экрана, гибель процесса, обрыв сети во время оплаты, TalkBack. | Kotlin · Jetpack Compose · Appium · Maestro |
| [**kan**](https://kan-self.vercel.app) | Веб-приложение | Английский на русском и казахском в виде игры: уровни A1–B2, подготовка к IELTS, кабинет учителя. Дипломный проект, созданный заново. Код закрыт. | FastAPI · PostgreSQL · React · TypeScript |
| [**kanFlow**](https://kanflow-app.vercel.app) | Веб-приложение | Личная платформа (PWA): учёт доходов и расходов и список дел с синхронизацией между устройствами. Код закрыт. | React · TypeScript · Supabase |
| [**kassa-api**](https://github.com/A160LKN/kassa-api) | API | Продажа билетов: одно место нельзя продать дважды, повтор запроса не создаёт второй заказ, вебхуки оплаты подписаны. [Документация](https://kassa-api-419n.onrender.com/docs) | Node.js · Fastify · Drizzle · PostgreSQL |
| [**kvalimetr**](https://github.com/A160LKN/kvalimetr) | Веб-приложение | Тренажёр экзаменов в одном файле: более 700 вопросов с разбором ошибок, база проверяется в CI. [Открыть](https://a160lkn.github.io/kvalimetr/) | JavaScript · HTML · CSS |
| [**saucedemo-autotests-java**](https://github.com/A160LKN/saucedemo-autotests-java) · [**saucedemo-autotests-python**](https://github.com/A160LKN/saucedemo-autotests-python) | Тесты | Один набор UI-тестов демо-магазина на двух языках для сравнения подходов. | Java · JUnit 5 · Python · pytest · Selenium |
| [**shop-api**](https://github.com/A160LKN/shop-api) · [**shop-web**](https://github.com/A160LKN/shop-web) | Веб-приложение | Интернет-магазин с админкой: защита от продажи сверх остатка, контракт API и клиента сверяется в CI. [Демо](https://shop-web-azure.vercel.app) | FastAPI · PostgreSQL · React · k6 |
| [**sql-trainer**](https://github.com/A160LKN/sql-trainer) | Тренажёр | 15 задач по SQL для тестировщиков с автоматической проверкой решений. | SQL · SQLite · Python |
| [**TaskFlow**](https://github.com/A160LKN/TaskFlow) · [**taskflow-autotests**](https://github.com/A160LKN/taskflow-autotests) | Приложение и тесты | Трекер задач на чистом JavaScript и UI-тесты к нему с Page Object. [Отчёт Allure](https://a160lkn.github.io/taskflow-autotests/) | JavaScript · Python · Selenium · pytest |

## Компетенции

| Область | Чем занимаюсь | Инструменты |
| --- | --- | --- |
| **Автоматизация тестирования** | UI, API, контрактные и нагрузочные тесты с отчётами в CI | Playwright · Selenium · pytest · JUnit 5 · Vitest · Postman · k6 · Allure |
| **Мобильное тестирование** | Android на эмуляторе в CI: сбои сети, гибель процесса, доступность | Appium · Maestro |
| **Бэкенд и данные** | API, транзакции, одновременные запросы, очереди, проверка данных на дефекты | Python · FastAPI · Node.js · Fastify · Go · PostgreSQL · Kafka · gRPC |
| **Веб и мобильная разработка** | Одностраничные приложения, PWA, клиент для Android | TypeScript · React · Vite · Tailwind CSS · Kotlin · Jetpack Compose |
| **Инфраструктура и процессы** | Администрирование, контейнеры, CI/CD, развёртывание, мониторинг | Linux · Bash · Git · Docker · Kubernetes · GitHub Actions · Prometheus · Grafana · Vercel · Render · Supabase · Jira · Confluence |
| **Безопасность и доступность** | Права доступа, лимиты, уязвимости кода и зависимостей, WCAG | CodeQL · OWASP ZAP · Dependabot · axe · Lighthouse |

## Контакты

Открыт к профессиональному общению, интересным проектам и обмену опытом.

[aibolkazbayev@gmail.com](mailto:aibolkazbayev@gmail.com) · [LinkedIn](https://www.linkedin.com/in/aibolkazbayev/)
