"""Financial Data Acquisition.

SMV retrieves corporate financial information directly from the SEC's
XBRL database. This establishes a standardized foundation for processing
and comparing reported financial data across publicly traded companies.

Illustrative implementation adapted from SMV; AI-assisted development.
"""
import requests


def fetch_company_facts(cik, headers):
    url = (
        "https://data.sec.gov/api/xbrl/"
        f"companyfacts/CIK{cik:010d}.json"
    )
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    return response.json()
