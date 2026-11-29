# AI + Playwright Test Framework

A Python + Playwright test framework with one twist: when a test fails, AI explains why. Then I test whether the AI is actually right.

🚧 **Work in progress. Building in public.**

## Why

AI in testing is everywhere, but most claims are never measured. This project adds AI failure triage to a real framework, then checks it against 20 deliberate failures with known causes.

## Plan

- [*] **Phase 1:** Page objects + UI tests on [Sauce Demo](https://www.saucedemo.com)
- [ ] **Phase 2:** API tests on [Restful-booker](https://restful-booker.herokuapp.com/apidoc/index.html) + CI with GitHub Actions
- [ ] **Phase 3:** AI failure triage: product bug, broken locator, timing, environment or test data
- [ ] **Phase 4:** Scorecard: 20 deliberate failures, how often the AI gets it right

## Rules for the AI

1. It never edits test files or assertions
2. It never sees credentials
3. A person reviews every suggestion

## Run it

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
pytest -v
```

## Stack

Python · pytest · Playwright · GitHub Actions

## Author

Syed Afridy Hussain · QA / SDET · Dublin
[LinkedIn](https://www.linkedin.com/in/afridy)
