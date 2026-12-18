"""Build from the repository root or plugin directory. Requires PyYAML and jsonschema."""
import hashlib
import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

import jsonschema
import yaml

root = Path(__file__).resolve().parent
skill = root / 'skills/tsyss-wiring'
manifest = json.loads((root / 'plugin.json').read_text())
schema = json.loads(Path(sys.argv[1]).read_text())
if not __debug__:
    raise RuntimeError("Run without -O")
assert schema['$id'] == manifest['$schema']
jsonschema.validate(manifest, schema)
assert manifest['license'] == 'CC-BY-4.0'
assert set(manifest['extensions']) == {'com.openai'}
assert set(manifest['extensions']['com.openai']) == {'interface'}
ui = manifest['extensions']['com.openai']['interface']
assert ui['developerName'] == manifest['author']['name'] == 'Sergey Tsyss'
assert ui['category'] == 'Developer Tools'
assert re.fullmatch(r'\d+\.\d+\.\d+', manifest['version'])
for field, limit in [('shortDescription',30), ('displayName',30), ('longDescription',4000)]:
    value = ui[field]
    assert 0 < len(value.strip()) <= len(value) <= limit
    assert field == 'longDescription' or len(value.splitlines()) == 1
prompts = ui['defaultPrompt']
assert len(prompts) == len({' '.join(p.lower().split()) for p in prompts}) <= 3
assert all(0 < len(p.strip()) <= len(p) <= 128 and '\n' not in p for p in prompts)
files = [root / 'plugin.json', skill / 'SKILL.md', skill / 'references/audit.md']
for key in ('logo', 'composerIcon'):
    path = root / ui[key]
    assert ui[key].startswith('./assets/') and path.stat().st_size <= 5*1024**2
    svg = ET.parse(path).getroot()
    assert svg.tag == '{http://www.w3.org/2000/svg}svg'
    assert 48 <= int(svg.get('width')) == int(svg.get('height')) <= 4096
    files.append(path)
head, data, body = files[1].read_text().split('---', 2)
meta = yaml.safe_load(data)
assert not head and meta['name'] == skill.name and body.strip()
assert 0 < len(meta['description']) <= 1024
for link in re.findall(r'\]\(([^)]+)\)', body):
    assert (skill / link).is_file()
for name in ('Tsyss_Standard_EN.md', 'Tsyss_Standard_RU.md', 'LICENSE.md'):
    ref = skill / 'references' / name
    assert ref.read_bytes() == (root.parent / name).read_bytes(), name
    files.append(ref)
archive = root / f"{manifest['name']}-{manifest['version']}.zip"
with zipfile.ZipFile(archive, 'w') as z:
    for path in files:
        assert path.resolve().is_relative_to(root) and not path.is_symlink()
        info = zipfile.ZipInfo(path.relative_to(root).as_posix())
        info.external_attr = 0o100644 << 16
        z.writestr(info, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None and len(z.namelist()) == len(files)
    for path in files:
        assert z.read(path.relative_to(root).as_posix()) == path.read_bytes()
print(hashlib.sha256(archive.read_bytes()).hexdigest(), archive.name)
