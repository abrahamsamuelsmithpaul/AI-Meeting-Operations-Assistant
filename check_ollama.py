import requests

base = 'http://34.207.216.209:11434'

paths = [
    '/',
    '/api',
    '/api/version',
    '/api/status',
    '/api/models',
    '/api/model',
    '/api/generate',
    '/api/generate/',
    '/v1',
    '/v1/models',
    '/v1/generate',
    '/model',
    '/models',
]

print('GET probes:')
for path in paths:
    try:
        r = requests.get(base + path, timeout=10)
        print(f"GET {path}: {r.status_code} {r.headers.get('content-type')} {r.text[:200].replace('\n', ' ')}")
    except Exception as e:
        print(f"GET {path}: ERROR {repr(e)}")

print('\nPOST generate probes:')
models = [
    'llama3.1:8b',
    'llama3.1',
    'llama3',
    'llama2',
    'llama2:13b',
    'mistral',
    'gpt-4o',
    'alloy',
    'vicuna',
    'llama',
    '',
]
payload_base = {'prompt': 'Hello', 'stream': False}
for path in ['/api/generate', '/api/generate/', '/v1/generate', '/generate']:
    for model in models:
        payload = payload_base.copy()
        payload['model'] = model
        try:
            r = requests.post(base + path, json=payload, timeout=10)
            print(f"POST {path} model={model!r}: {r.status_code} {r.headers.get('content-type')} {r.text[:200].replace('\n', ' ')}")
        except Exception as e:
            print(f"POST {path} model={model!r}: ERROR {repr(e)}")
