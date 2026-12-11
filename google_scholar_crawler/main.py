import json
import os
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import yaml
from scholarly import scholarly


def main():
    crawler_dir = Path(__file__).resolve().parent
    config_file = crawler_dir.parent / '_config.yml'
    config = yaml.safe_load(config_file.read_text(encoding='utf-8'))
    profile = urlsplit(config['author']['googlescholar'])
    scholar_id = os.environ.get('GOOGLE_SCHOLAR_ID') or parse_qs(profile.query)['user'][0]

    scholarly.set_timeout(20)
    scholarly.set_retries(2)
    author = scholarly.search_author_id(scholar_id)
    author = scholarly.fill(author, sections=['basics', 'indices', 'counts', 'publications'])
    citations = author.get('citedby')
    if type(citations) is not int or citations < 0:
        raise ValueError('Google Scholar did not return a valid citation total')

    author['updated'] = datetime.now(timezone.utc).isoformat(timespec='seconds')
    author['publications'] = {paper['author_pub_id']: paper for paper in author['publications']}
    badge = {'schemaVersion': 1, 'label': 'citations', 'message': str(citations)}

    results = crawler_dir / 'results'
    results.mkdir(exist_ok=True)
    for filename, data in [('gs_data.json', author), ('gs_data_shieldsio.json', badge)]:
        (results / filename).write_text(json.dumps(data, ensure_ascii=False) + '\n', encoding='utf-8')

    print(f'Google Scholar citations: {citations}')


if __name__ == '__main__':
    main()
