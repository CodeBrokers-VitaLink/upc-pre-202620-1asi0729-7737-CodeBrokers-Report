"""Inventory report URLs and optionally PDF annotations; check public HTTP access.

Usage: python scripts/check_links.py [--pdf path.pdf] [--output docs/link-audit.json]
HTTP success does not establish video playback or application correctness.
"""
import argparse
import concurrent.futures
import datetime
import json
from pathlib import Path
import re
import urllib.error
import urllib.request
import urllib.parse

ROOT = Path(__file__).resolve().parents[1]


def inventory(pdf=None):
    found = {}
    for path in sorted((ROOT / 'report').rglob('*.md')):
        for number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
            for match in re.finditer(r'https?://[^\s<>"{}\[\]`)*]+', line):
                url = match.group().rstrip(').,;').replace(r'\&', '&').replace(r'\%', '%')
                found.setdefault(url, []).append(f'{path.relative_to(ROOT).as_posix()}:{number}')
    if pdf:
        from pypdf import PdfReader
        for number, page in enumerate(PdfReader(pdf).pages, 1):
            for annotation in page.get('/Annots', []):
                uri = annotation.get_object().get('/A', {}).get('/URI')
                if uri and str(uri).startswith(('http://', 'https://')):
                    found.setdefault(str(uri), []).append(f'PDF:{number}')
    return found


def check(item):
    url, locations = item
    result = dict(url=url, locations=locations)
    try:
        request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (report link audit)'})
        with urllib.request.urlopen(request, timeout=35) as response:
            body = response.read(200000).decode('utf-8', errors='replace').lower()
            final = response.url
            status = 'reachable'
            if any(token in final.lower() for token in ('login.microsoftonline', 'login.live.com', '/signin', '/login')):
                status = 'authentication_required'
            elif '/invite/accept-board' in final.lower():
                status = 'manual_review'
            elif any(token in body for token in ('sign in to your account', 'this video is unavailable', 'video unavailable', 'this board is private')):
                status = 'manual_review'
            result.update(status=status, http=response.status, final_url=final)
    except urllib.error.HTTPError as error:
        result.update(status='authentication_required' if error.code == 401 else 'http_error', http=error.code, final_url=error.url)
    except Exception as error:
        result.update(status='unverified', error=str(error))
    # GitHub's HTML gateway can time out while its API still confirms the target.
    parsed = urllib.parse.urlsplit(url)
    parts = parsed.path.strip('/').split('/')
    if parsed.hostname == 'github.com' and len(parts) >= 2 and parts[0] != 'user-attachments' and result['status'] != 'reachable':
        endpoint = 'https://api.github.com/repos/' + '/'.join(parts[:2])
        if len(parts) >= 4:
            kind, ref = parts[2:4]
            if kind in ('tree', 'commit'):
                endpoint += '/commits/' + ref
            elif kind == 'pull':
                endpoint += '/pulls/' + ref
            elif kind == 'blob':
                endpoint += '/contents/' + '/'.join(parts[4:]) + '?ref=' + ref
        try:
            with urllib.request.urlopen(urllib.request.Request(endpoint, headers={'User-Agent': 'report-link-audit'}), timeout=20) as response:
                result['github_api'] = dict(url=endpoint, http=response.status)
        except Exception as error:
            result['github_api'] = dict(url=endpoint, error=str(error))
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pdf')
    parser.add_argument('--output', default='docs/link-audit.json')
    args = parser.parse_args()
    urls = inventory(args.pdf)
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
        results = list(pool.map(check, urls.items()))
    output = ROOT / args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(dict(checked_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                                     scope='Anonymous HTTP GET; not playback or functional testing',
                                     links=results), ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    from collections import Counter
    print(json.dumps(dict(Counter(row['status'] for row in results))))
    for row in results:
        if row['status'] != 'reachable':
            print(row.get('http', ''), row['status'], row['url'], row.get('error', ''))
