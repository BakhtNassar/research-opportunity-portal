"""Real HTTP/MySQL CRUD test. Start the server first; only its own rows are deleted."""
import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError
import os

BASE = os.getenv('TEST_BASE_URL', 'http://127.0.0.1:5000') + '/api/opportunities'
created = []


def request(method, path='', data=None, expected=200):
    body = None if data is None else json.dumps(data).encode()
    req = Request(BASE + path, data=body, method=method, headers={'Content-Type': 'application/json'})
    try:
        response = urlopen(req, timeout=15)
    except HTTPError as error:
        response = error
    with response:
        result = json.load(response)
        assert response.status == expected, (method, path, response.status, result)
    print(f'PASS {method} {path or "/"}: {expected}')
    return result


try:
    for title in ['NLP Research', 'Network Security', 'Computer Vision']:
        row = request('POST', data=dict(title=title, description='Integration test record',
            research_area='Computing', faculty_name='Test Faculty', department='CS',
            required_skills='Python', available_positions=2,
            application_deadline='2027-12-31', status='Open'), expected=201)
        created.append(row['id'])
    rows = request('GET')
    assert set(created).issubset({row['id'] for row in rows})
    identifier = created[0]
    row = request('GET', f'/{identifier}')
    del row['id']
    row['title'] = 'Updated NLP Research'
    updated = request('PUT', f'/{identifier}', row)
    assert updated['title'] == row['title']
    row['status'] = 'Closed'
    closed = request('PUT', f'/{identifier}', row)
    assert closed['status'] == 'Closed'
    assert request('GET', f'/{identifier}')['status'] == 'Closed'
    request('DELETE', f'/{identifier}')
    created.remove(identifier)
    request('GET', f'/{identifier}', expected=404)
    request('PUT', f'/{identifier}', row, expected=404)
    request('DELETE', f'/{identifier}', expected=404)
    request('POST', data={'title': ''}, expected=400)
    print('Real HTTP/database workflow passed.')
finally:
    for identifier in created:
        request('DELETE', f'/{identifier}')
