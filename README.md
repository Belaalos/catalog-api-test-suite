# DummyJSON API tests (pytest + requests)

![CI](https://github.com/Belaalos/catalog-api-test-suite/actions/workflows/tests.yml/badge.svg)

API tests for [dummyjson.com](https://dummyjson.com), a free fake REST API. Written in Python with pytest and requests, with JSON schema checks on the product response and an HTML report.

## Coverage

| File | What it checks |
|---|---|
| `tests/test_products.py` | single product, limit, pagination (skip), search, sorting, category filter, 404 for unknown id, parametrized ids |
| `tests/test_auth.py` | login success, wrong password, unknown user, `/auth/me` with and without token |
| `tests/test_carts.py` | get cart, add, update, delete, carts of one user |

21 tests. A few are tagged `smoke`.

## Run it

```bash
git clone https://github.com/Belaalos/catalog-api-test-suite.git
cd catalog-api-test-suite
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest                 # everything
pytest -m smoke        # quick run
```

![pytest report](docs/report.png)

The HTML report is saved to `reports/report.html`. The suite also runs on GitHub Actions for every push.

## Notes

I wrote down a couple of odd API behaviours I hit while writing the tests in [docs/findings.md](docs/findings.md).

Belal Magdy | QA automation | [LinkedIn](https://www.linkedin.com/in/belal-magdy-23sep2001)
