# Geo GraphQL API Suite

![CI](https://github.com/Belaalos/geo-graphql-api-suite/actions/workflows/ci.yml/badge.svg)

pytest tests against the public [Countries GraphQL API](https://github.com/trevorblades/countries): plain queries, variables, nested fields, filters and negative cases.

## What is covered

- A list query returns every country and includes Egypt
- Query variables fetch one country by code and check its fields
- An unknown code comes back `null` instead of an error
- Continents always nest a non-empty country list
- Filters return exactly the matching rows

## Run it locally

```bash
pip install -r requirements.txt
pytest -v
```

The suite hits the live endpoint, so CI on `main` doubles as a small availability monitor for the API.
