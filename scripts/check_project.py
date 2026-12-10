import json
import sys
from pathlib import Path

path = Path('data/site-settings.json')

if not path.is_file():
    print('FAIL: AtlasStore project check - configuration file missing')
    sys.exit(1)

settings = json.loads(path.read_text())
message = settings.get('banner', {}).get('message')

if not isinstance(message, str) or not message.strip():
    print('FAIL: AtlasStore project check - banner.message must be a non-empty string')
    sys.exit(1)

print('PASS: AtlasStore project checks passed')
