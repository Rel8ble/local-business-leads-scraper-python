# Local Business Leads Scraper - Python example

Type a city and a business type, get a lead list with **name, phone, email, website, Facebook / Instagram / LinkedIn, address, ZIP and coordinates**. The data is the **Overture Maps Foundation places dataset** (open data, about 90 million places, refreshed monthly, CDLA Permissive 2.0), so there is no Google, no browser, no proxy and nothing to get blocked.

`example.py` writes `leads.csv` and prints contact coverage.

## Run it

```bash
pip install -r requirements.txt
export APIFY_TOKEN=your_token        # Windows: set APIFY_TOKEN=your_token
python example.py "Austin, TX" "dentist,plumber"
```

Get a token in Apify Console > Settings > API & Integrations. The Apify free plan's monthly credit covers small tests. Uses apify-client v3 (`run.default_dataset_id`).

## Sample output

Real rows in [sample-output.json](sample-output.json) (Austin, TX, 6 Dec 2026 run).

## Measured (6 Dec 2026)

- Austin dentists: 394 rows in 5.7 s; 99.7% phone, 88% website, 56% email.
- **$0.25 per 1,000 leads**, no start fee; `withEmailOnly` skips rows without an email at no charge.

## Limits

- Not Google: no star ratings, reviews, opening hours or photos. Very new or tiny businesses can be missing and some listings are stale; filter on `confidence` and `operatingStatus`.
- Contact coverage is best in North America and Europe.
- Clean emails before sending: see [email-validator-python](https://github.com/Rel8ble/email-validator-python).

## Links

- Actor: [Local Business Leads Scraper on Apify Store](https://apify.com/rel8ble/local-business-leads-scraper)
- More scrapers: [apify.com/rel8ble](https://apify.com/rel8ble) and the catalog repo [Rel8ble/rel8ble-scrapers-mcp](https://github.com/Rel8ble/rel8ble-scrapers-mcp)

Disclosure: I built the actor; it is a paid pay-per-result tool. This repo is MIT-licensed example code.
