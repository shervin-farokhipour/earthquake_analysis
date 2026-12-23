"""دریافت نسخه عمومی مستندشده. فایل موجود بدون درخواست صریح بازنویسی نمی‌شود."""
from pathlib import Path
import gzip
import hashlib
import json
import requests
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

ROOT = Path(__file__).resolve().parent
manifest = json.loads((ROOT / 'data/source_manifest.json').read_text(encoding='utf-8'))
target = ROOT / 'data/raw/earthquakes.csv.gz'
temporary = target.with_suffix('.gz.part')
target.parent.mkdir(parents=True, exist_ok=True)

if target.exists():
    print('Raw data already exists:', target)
else:
    try:
        for i, info in enumerate(manifest['files']):
            print('Downloading', info['file'], flush=True)
            digest = hashlib.sha256()
            first_line = True
            pending = b''
            with requests.get(info['url'], stream=True, timeout=90) as response:
                response.raise_for_status()
                with gzip.open(temporary, 'wb' if i == 0 else 'ab', compresslevel=5) as output:
                    for block in response.iter_content(1024 * 1024):
                        digest.update(block)
                        if i > 0 and first_line:
                            pending += block
                            if b'\n' not in pending:
                                continue
                            block = pending.split(b'\n', 1)[1]
                            first_line = False
                            pending = b''
                        output.write(block)
            if digest.hexdigest() != info['sha256']:
                raise ValueError('Checksum mismatch: ' + info['file'])
        temporary.replace(target)
        print('Downloaded and verified:', target)
    except Exception:
        if temporary.exists():
            temporary.unlink()
        raise
