# QA Automation Showcase

[![CI](https://github.com/Srotrekl/QA_automation_showcase/actions/workflows/tests.yml/badge.svg)](https://github.com/Srotrekl/QA_automation_showcase/actions/workflows/tests.yml)
[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://www.python.org/)
[![Tests](https://img.shields.io/badge/tests-81-blue)](#test-coverage)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

End-to-end UI and REST API test suite for **SauceDemo** and **Restful Booker** — pytest, Playwright, Allure reporting, Postman/Newman, CI/CD on every push.

**81 tests (56 API, 25 UI) · 2 browsers and 3 Python versions in CI · documented bug report**

---

## Why I built this

UI and API checks are a large part of everyday test automation. I built this project to practise Playwright with Page Objects and REST API testing with pytest, including writing up a defect that the tests cover.

---

## What this demonstrates

| Skill | How it shows up |
|---|---|
| **UI E2E testing** | Playwright + Page Object Model across login, cart, checkout flows |
| **REST API testing** | pytest + requests: auth, CRUD, negative and edge cases, Pydantic response validation |
| **Test design** | Smoke / regression / negative / edge case markers; test data from JSON, CSV and Faker |
| **Reporting** | Allure with step-level detail, screenshots on failure |
| **CI/CD** | GitHub Actions: lint, API tests on Python 3.11 to 3.13, UI tests on Chromium and Firefox, Newman, Allure report artifact |
| **Tool breadth** | Same API domain tested twice — pytest/requests + Postman/Newman |
| **Bug reporting** | Defect documented with reproduction steps and severity |

---

## Tech Stack

| Technology | Version | Purpose |
|---|---|---|
| **pytest** | 9.0.2 | Test runner, fixtures, markers |
| **Playwright** | 1.58.0 | Browser automation (Page Object Model) |
| **requests** | 2.32.5 | REST API testing |
| **Pydantic** | 2.12.5 | API response validation |
| **Faker** | 33.3.1 | Test data generation |
| **Allure** | 2.15.3 | Reporting: steps, screenshots, attachments |
| **pydantic-settings** | 2.13.1 | Typed environment configuration |
| **ruff** | 0.15.7 | Linting |
| **GitHub Actions** | — | CI/CD pipeline |

---

## Project Structure

```
qa-automation-showcase/
├── config/          # Centralised env variable configuration
├── docs/            # Test strategy, bug report template, findings
├── models/          # Pydantic request and response models
├── pages/           # Page Object Model (SauceDemo)
├── postman/         # Postman collection + Newman CI integration
├── services/        # Service object for the Restful Booker API
├── tests/
│   ├── api/         # REST API tests and their JSON/CSV data
│   └── ui/          # UI E2E tests (SauceDemo)
├── test_data/       # UI test data
├── utils/           # Data factory, logger, Allure helpers
├── .env.example     # Environment variable template
├── pyproject.toml   # pytest + ruff configuration
└── requirements.txt # Pinned dependencies
```

---

## Quick Start

```bash
git clone https://github.com/Srotrekl/QA_automation_showcase.git
cd QA_automation_showcase

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
playwright install chromium

cp .env.example .env
pytest -m smoke
```

---

## Running Tests

```bash
pytest -m smoke          # Quick sanity check
pytest -m regression     # Full regression suite
pytest tests/api/ -v     # API tests only
pytest tests/ui/ -v      # UI tests only
pytest -m negative       # Negative scenarios
```

---

## Allure Report

![Allure report overview](docs/assets/allure-overview.png)

*Allure overview from an earlier local run, before the API tests were expanded.*

```bash
pytest --alluredir=allure-results
allure serve allure-results
```

> Requires Java 8+ and Allure CLI: `npm install -g allure-commandline`

---

## Test Coverage

| Area | Tests |
|---|---:|
| Login (UI) | 7 |
| Inventory (UI) | 10 |
| Cart and checkout (UI) | 8 |
| Auth (API) | 11 |
| Booking create, read, update, delete (API) | 37 |
| Health check and first basic tests (API) | 8 |

Full coverage matrix: [docs/TEST_STRATEGY.md](docs/TEST_STRATEGY.md)

---

## Real Findings

The suite covers a defect of the SauceDemo `problem_user` account, which is broken on purpose for testing practice:

| ID | Description | Severity | Report |
|---|---|---|---|
| BUG-001 | `problem_user` account shows identical broken images for all products instead of unique photos | Major | [docs/findings/BUG-001_problem_user_broken_images.md](docs/findings/BUG-001_problem_user_broken_images.md) |

---

## Postman + Newman

The same Restful Booker API is tested a second time using Postman collections, demonstrating tool-level API testing alongside code-level (pytest/requests).

- Request chaining via environment variables (auth token → bookingId → data assertion)
- Assertions in the Tests tab, negative cases (missing booking → 404, no auth → 403)
- CI runs the collection automatically via Newman in a separate job

```bash
newman run postman/Restful_Booker.postman_collection.json -e postman/environment.json
```

---

## Documentation

- [Test Strategy](docs/TEST_STRATEGY.md)
- [Bug Report Template](docs/BUG_REPORT_TEMPLATE.md)
- [Project Context](docs/PROJECT.md)

---

## What I learned

- Page Objects keep locators in one place, so a change in the page is fixed once instead of in every test.
- A strict `xfail` test can document a known defect (BUG-001) without turning the suite red, and it reports when the defect disappears.
- `locator.count()` does not wait for the page to render, which made CI fail. Playwright `expect` assertions retry until the page is ready.

## How I built it

This is a self-study project built with AI assistance (Claude Code). I designed the test scenarios, gave the instructions, and reviewed and verified the results.

## What I'd improve next

- Tighten the API edge case tests that accept several status codes, so each one can actually fail.
- Publish the Allure report online so it can be opened without downloading an artifact.

---

## Author

**Štěpán Rotrekl**, QA Tester
[LinkedIn](https://www.linkedin.com/in/%C5%A1t%C4%9Bp%C3%A1n-rotrekl-41ba2b252) · [GitHub](https://github.com/Srotrekl)
