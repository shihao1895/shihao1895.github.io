import json
import os
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import URLError
from urllib.parse import parse_qs, urlencode, urlsplit
from urllib.request import urlopen

import yaml
from scholarly import scholarly


def fetch_via_serpapi(scholar_id, api_key):
    query = urlencode({
        'engine': 'google_scholar_author',
        'author_id': scholar_id,
        'api_key': api_key,
        'hl': 'en',
        'num': 100,
    })
    try:
        with urlopen(f'https://serpapi.com/search.json?{query}', timeout=30) as response:
            data = json.load(response)
    except (URLError, TimeoutError):
        raise RuntimeError('Could not retrieve the Google Scholar profile through SerpApi') from None

    if data.get('error'):
        raise RuntimeError('SerpApi could not retrieve the Google Scholar profile')

    citation_table = data.get('cited_by', {}).get('table', [])
    citations = next((row['citations'].get('all') for row in citation_table if 'citations' in row), None)
    publications = {
        article['citation_id']: {'num_citations': article.get('cited_by', {}).get('value', 0)}
        for article in data.get('articles', [])
    }
    return {
        'name': data.get('author', {}).get('name'),
        'scholar_id': scholar_id,
        'citedby': citations,
        'publications': publications,
    }


def main():
    crawler_dir = Path(__file__).resolve().parent
    config_file = crawler_dir.parent / '_config.yml'
    config = yaml.safe_load(config_file.read_text(encoding='utf-8'))
    profile = urlsplit(config['author']['googlescholar'])
    scholar_id = os.environ.get('GOOGLE_SCHOLAR_ID') or parse_qs(profile.query)['user'][0]

    api_key = os.environ.get('SERPAPI_API_KEY')
    if api_key:
        author = fetch_via_serpapi(scholar_id, api_key)
    else:
        scholarly.set_timeout(20)
        scholarly.set_retries(2)
        author = scholarly.search_author_id(scholar_id)
        author = scholarly.fill(author, sections=['basics', 'indices', 'counts', 'publications'])
        author['publications'] = {paper['author_pub_id']: paper for paper in author['publications']}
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
