import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlsplit
from urllib.request import Request, urlopen

import yaml


def fetch_profile(scholar_id):
    token = os.environ.get('APIFY_API_TOKEN', '').strip()
    token = token.removeprefix('Bearer ').strip().strip('"').strip("'")
    if not token:
        raise RuntimeError('Set APIFY_API_TOKEN in GitHub Actions secrets')

    url = ('https://api.apify.com/v2/actors/scrapewise~google-scholar-scraper/'
           'run-sync-get-dataset-items?timeout=180&maxTotalChargeUsd=0.01')
    payload = {'authorProfiles': [scholar_id], 'maxArticlesPerAuthor': 0}
    request = Request(url, data=json.dumps(payload).encode(), headers={
        'Authorization': f'Bearer {token}', 'Content-Type': 'application/json',
    })
    try:
        with urlopen(request, timeout=210) as response:
            rows = json.load(response)
    except HTTPError as error:
        try:
            reason = json.load(error)['error']['type']
        except (ValueError, KeyError, TypeError):
            reason = None
        if not isinstance(reason, str) or not re.fullmatch('[a-z-]{3,64}', reason):
            reason = 'unknown'
        raise RuntimeError(f'Apify HTTP {error.code} ({reason})') from None
    if not isinstance(rows, list) or len(rows) != 1:
        raise ValueError('Expected one Apify profile')
    row = rows[0]
    if row.get('type') != 'author' or row.get('profileId') != scholar_id:
        raise ValueError('Missing or mismatched Apify author profile')
    return {
        'name': row.get('name'),
        'scholar_id': scholar_id,
        'citedby': row.get('citationsAll'),
        'source': 'apify/scrapewise/google-scholar-scraper',
    }


def main():
    crawler_dir = Path(__file__).resolve().parent
    config_file = crawler_dir.parent / '_config.yml'
    config = yaml.safe_load(config_file.read_text(encoding='utf-8'))
    profile = urlsplit(config['author']['googlescholar'])
    scholar_id = os.environ.get('GOOGLE_SCHOLAR_ID') or parse_qs(profile.query)['user'][0]

    author = fetch_profile(scholar_id)
    citations = author.get('citedby')
    if type(citations) is not int or citations < 0:
        raise ValueError('Google Scholar did not return a valid citation total')

    author['updated'] = datetime.now(timezone.utc).isoformat(timespec='seconds')
    badge = {'schemaVersion': 1, 'label': 'citations', 'message': str(citations)}

    results = crawler_dir / 'results'
    results.mkdir(exist_ok=True)
    for filename, data in [('gs_data.json', author), ('gs_data_shieldsio.json', badge)]:
        (results / filename).write_text(json.dumps(data, ensure_ascii=False) + '\n', encoding='utf-8')

    print(f'Google Scholar citations: {citations}')


if __name__ == '__main__':
    main()
