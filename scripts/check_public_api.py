"""Capture non-mutating public deployment checks and export Postman examples.

Run: python scripts/check_public_api.py
No credentials are sent and no domain records are created or modified.
"""
import concurrent.futures
import base64
import datetime
import json
from pathlib import Path
import time
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com'
OUTPUT = ROOT / 'docs' / 'api'
CASES = [
    ('API-01', 'Swagger UI', 'GET', '/swagger-ui/index.html', None, 200),
    ('API-02', 'OpenAPI JSON', 'GET', '/v3/api-docs', None, 200),
    ('API-03', 'Providers: clinics', 'GET', '/api/v1/clinics', None, 200),
    ('API-04', 'Providers: doctors', 'GET', '/api/v1/doctors', None, 200),
    ('API-05', 'IAM: current user without session', 'GET', '/api/v1/users/me', None, 401),
    ('API-06', 'Care: alerts without session', 'GET', '/api/v1/alerts', None, 401),
    ('API-07', 'Care: records without session', 'GET', '/api/v1/records', None, 401),
    ('API-08', 'Care: patients without session', 'GET', '/api/v1/patients', None, 401),
    ('API-09', 'IAM: empty sign-in body', 'POST', '/api/v1/auth/sign-in', {}, 400),
    ('API-10', 'Providers: invalid demonstration license', 'GET', '/api/v1/medical-registry/AUDIT-NOT-A-LICENSE', None, 400),
]


def capture(case):
    ident, name, method, path, payload, expected = case
    headers = {'Accept': 'application/json', 'User-Agent': 'VitaLink-documentation-check/1.0'}
    data = None if payload is None else json.dumps(payload).encode()
    if data is not None:
        headers['Content-Type'] = 'application/json'
    if path.endswith('.html'):
        headers['Accept'] = 'text/html'
    result = dict(id=ident, name=name, environment='public-render', method=method,
                  path=path, url=BASE + path, request_headers=headers,
                  request_body=payload, expected_status=expected,
                  checked_at=datetime.datetime.now(datetime.timezone.utc).isoformat())
    started = time.monotonic()
    try:
        request = urllib.request.Request(BASE + path, data=data, headers=headers, method=method)
        try:
            response = urllib.request.urlopen(request, timeout=45)
        except urllib.error.HTTPError as error:
            response = error
        with response:
            raw_body = response.read()
            encoding = response.headers.get_content_charset() or 'utf-8'
            try:
                body = raw_body.decode(encoding)
            except UnicodeDecodeError:
                encoding = 'iso-8859-1'
                body = raw_body.decode(encoding)
            result.update(http_status=response.code, reason=response.reason,
                          final_url=response.url, body=body, body_encoding=encoding,
                          raw_body_base64=base64.b64encode(raw_body).decode('ascii'),
                          response_headers={key: value for key, value in response.headers.items()
                                            if key.lower() in ('content-type', 'date', 'cache-control',
                                                               'access-control-allow-origin')})
            result['outcome'] = 'matched' if response.code == expected else 'unexpected_status'
    except Exception as error:
        result.update(outcome='transport_error', error=str(error))
    result['elapsed_ms'] = round((time.monotonic() - started) * 1000)
    return result


def export(results):
    OUTPUT.mkdir(parents=True, exist_ok=True)
    (OUTPUT / 'public-results.json').write_text(json.dumps(dict(
        base_url=BASE, environment='Public deployment, not localhost',
        scope='Anonymous requests; no authenticated success or mutation checks',
        results=results), ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    items = []
    contract = None
    for row in results:
        request = dict(method=row['method'], auth={'type': 'noauth'},
                       header=[dict(key=k, value=v) for k, v in row['request_headers'].items()],
                       url='{{baseUrl}}' + row['path'])
        if row['request_body'] is not None:
            request['body'] = dict(mode='raw', raw=json.dumps(row['request_body']),
                                   options={'raw': {'language': 'json'}})
        examples = []
        if 'http_status' in row:
            examples.append(dict(name='Real public response ' + row['checked_at'],
                                 originalRequest=request, status=str(row['reason']),
                                 code=row['http_status'], header=[dict(key=k, value=v)
                                 for k, v in row['response_headers'].items()], body=row['body']))
        items.append(dict(name=row['id'] + ' ' + row['name'], request=request, response=examples,
                          event=[dict(listen='test', script=dict(type='text/javascript', exec=[
                              'pm.test("Expected HTTP status", function () {',
                              f'  pm.response.to.have.status({row["expected_status"]});', '});']))]))
        if row['id'] == 'API-02' and row.get('http_status') == 200:
            contract = json.loads(row['body'])
            (OUTPUT / 'openapi-public.json').write_text(json.dumps(contract, ensure_ascii=False, indent=2)
                                                       + '\n', encoding='utf-8')
    collection = dict(info=dict(name='VitaLink public deployment evidence',
                               schema='https://schema.getpostman.com/json/collection/v2.1.0/collection.json',
                               description='Real anonymous public responses. Only the public environment was executed. '
                                           'Localhost is a separate unexecuted environment. No credentials or tokens.'),
                      variable=[dict(key='baseUrl', value=BASE)], item=items)
    (OUTPUT / 'vitalink-public.postman_collection.json').write_text(json.dumps(collection, ensure_ascii=False, indent=2)
                                                                  + '\n', encoding='utf-8')
    for name, base, executed in [('public', BASE, True), ('local', 'http://localhost:8080', False)]:
        env = dict(name='VitaLink ' + name + (' (executed)' if executed else ' (NOT executed)'),
                   values=[dict(key='baseUrl', value=base, type='default', enabled=True)],
                   _postman_variable_scope='environment')
        (OUTPUT / f'vitalink-{name}.postman_environment.json').write_text(json.dumps(env, indent=2) + '\n', encoding='utf-8')
    if contract:
        for row in results:
            operation = contract.get('paths', {}).get(row['path'], {}).get(row['method'].lower())
            if row['id'] == 'API-10':
                operation = contract['paths']['/api/v1/medical-registry/{license}']['get']
            if operation:
                row['openapi_operation_id'] = operation.get('operationId')
                row['openapi_response_codes'] = list(operation.get('responses', {}))
        (OUTPUT / 'public-results.json').write_text(json.dumps(dict(
            base_url=BASE, environment='Public deployment, not localhost',
            scope='Anonymous requests; no authenticated success or mutation checks',
            results=results), ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(capture, CASES))
    export(results)
    for row in results:
        print(row['id'], row.get('http_status', '-'), row['outcome'], row['path'])
