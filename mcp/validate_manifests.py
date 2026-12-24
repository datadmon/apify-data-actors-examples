"""Validate every server.json in this folder against the MCP Registry's JSON schema."""
import json
from pathlib import Path
from urllib.request import urlopen

import jsonschema

ROOT = Path(__file__).resolve().parent
SCHEMA = 'https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json'


def main():
    with urlopen(SCHEMA, timeout=60) as response:
        schema = json.load(response)
    manifests = sorted(ROOT.glob('*/server.json'))
    assert manifests, 'no server.json found'
    for path in manifests:
        slug = path.parent.name
        entry = json.loads(path.read_text(encoding='utf-8'))
        assert entry['$schema'] == SCHEMA, slug
        jsonschema.validate(entry, schema)
        assert entry['name'] == 'io.github.datadmon/' + slug
        assert len(entry['description']) <= 100 and len(entry['title']) <= 100, slug
        for remote in entry['remotes']:
            assert 'token=' not in remote['url']
            auth = next(h for h in remote['headers'] if h['name'] == 'Authorization')
            assert auth['isRequired'] and auth['isSecret']
        print('Validated', entry['name'], entry['version'])
    print(len(manifests), 'entries are valid')


if __name__ == '__main__':
    main()
