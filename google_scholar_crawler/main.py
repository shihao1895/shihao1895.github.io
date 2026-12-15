import json
import os
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlsplit
from urllib.request import urlopen

import yaml
from bs4 import BeautifulSoup


def fetch_profile(scholar_id):
    query = urlencode({'user': scholar_id, 'hl': 'en', 'pagesize': 100})
    with urlopen(f'https://scholar.google.com/citations?{query}', timeout=20) as response:
        page = BeautifulSoup(response.read(), 'html.parser')

    name = page.select_one('#gsc_prf_in')
    row = page.select_one('#gsc_rsb_st tbody tr')
    if not name or not row or row.td.get_text(strip=True) != 'Citations':
        raise ValueError('Scholar response missing profile or citation table')
    total = row.select_one('.gsc_rsb_std').get_text(strip=True).replace(',', '')
    publications = {}
    for paper in page.select('tr.gsc_a_tr'):
        link = paper.select_one('a.gsc_a_at[href]')
        if not link:
            continue
        paper_id = parse_qs(urlsplit(link['href']).query)['citation_for_view'][0]
        if not paper_id.startswith(scholar_id + ':'):
            raise ValueError('Unexpected Google Scholar author')
        count = paper.select_one('.gsc_a_ac')
        value = count.get_text(strip=True).replace(',', '') if count else ''
        publications[paper_id] = {'num_citations': int(value or 0)}
    return {
        'name': name.get_text(strip=True),
        'scholar_id': scholar_id,
        'citedby': int(total),
        'publications': publications,
    }


def fetch_badge(scholar_id):
    query = urlencode({'user': scholar_id})
    url = f'https://google-scholar-badge.vercel.app/citations?{query}'
    with urlopen(url, timeout=20) as response:
        badge = json.load(response)
    value = str(badge.get('message', ''))
    if badge.get('label') != 'Citations' or not value.isascii() or not value.isdecimal():
        raise ValueError('Scholar badge did not return a citation count')
    return {'scholar_id': scholar_id, 'citedby': int(value), 'source': 'google-scholar-badge'}


def fetch_author(scholar_id):
    try:
        return fetch_profile(scholar_id)
    except (OSError, ValueError, KeyError, AttributeError) as error:
        print(f'Direct Scholar request failed ({error}). Trying Google Scholar Badge.')
        return fetch_badge(scholar_id)


def main():
    crawler_dir = Path(__file__).resolve().parent
    config_file = crawler_dir.parent / '_config.yml'
    config = yaml.safe_load(config_file.read_text(encoding='utf-8'))
    profile = urlsplit(config['author']['googlescholar'])
    scholar_id = os.environ.get('GOOGLE_SCHOLAR_ID') or parse_qs(profile.query)['user'][0]

    author = fetch_author(scholar_id)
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
