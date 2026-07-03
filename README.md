# SauceDemo Automated Test Suite

An automated UI test suite for [SauceDemo](https://www.saucedemo.com), a public
e-commerce sandbox built specifically for QA automation practice. Built with
**Playwright + pytest** using the **Page Object Model (POM)** design pattern,
and wired into a **GitHub Actions CI pipeline** that runs the suite on every push.

## Why this project

This suite covers three critical user flows:
- **Authentication** — valid login, locked-out user, missing-field validation, invalid credentials
- **Cart & product listing** — adding/removing items, cart badge accuracy, price sorting (asc/desc)
- **Checkout** — full end-to-end purchase flow, and required-field validation

Each area mixes a `smoke` test (fast, critical-path) with `regression` tests
(edge cases, negative paths) — mirroring how a real QA team tags and prioritizes
tests to run smoke suites on every commit and full regression before releases.

## Project structure

```
qa-automation-portfolio/
├── pages/                  # Page Object Model — one class per screen
│   ├── base_page.py        # shared helpers (click, fill, get_text, is_visible)
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── test_login.py
│   ├── test_inventory.py
│   └── test_checkout.py
├── conftest.py              # shared fixtures (page setup, pre-authenticated session)
├── pytest.ini                # test markers (smoke / regression)
├── requirements.txt
└── .github/workflows/tests.yml   # CI: runs the suite on every push/PR
```

**Why Page Object Model?** Locators live in one place per page. If the app's
HTML changes, you update one file instead of hunting through every test —
this is the difference between a maintainable suite and one that breaks
constantly, which is exactly what interviewers ask about.

## Setup (run this locally — needs internet access to reach saucedemo.com)

```bash
# 1. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Install the Playwright browser binaries (one-time)
playwright install
```

## Running the tests

```bash
# Run everything, headless
pytest

# Run everything with a visible browser (great for demos/debugging)
pytest --headed

# Run only the fast smoke suite
pytest -m smoke

# Run only regression/edge-case tests
pytest -m regression

# Generate an HTML report
pytest --html=report.html --self-contained-html
```

## Continuous Integration

`.github/workflows/tests.yml` runs the full suite automatically on every push
and pull request to `main`, and uploads the HTML report as a build artifact.
Once this is pushed to GitHub, you'll see it run under the **Actions** tab —
worth screenshotting a green run for your resume/LinkedIn.

## What this project is meant to demonstrate

- Writing maintainable automation using the **Page Object Model**
- Structuring a suite with **pytest fixtures** to avoid repeating setup steps
- Covering both **happy paths and negative/edge cases**
- Tagging tests (**smoke vs. regression**) the way real QA teams prioritize execution
- Wiring tests into a **CI/CD pipeline** so they run automatically, not just on a laptop

## Possible next steps to extend this

- Add API-level tests with `requests` or Playwright's API testing support
- Add data-driven tests (parametrize login with multiple invalid credential pairs)
- Add visual regression checks (Playwright screenshot comparison)
- Swap SauceDemo for a second target app to show framework isn't hardcoded to one site
