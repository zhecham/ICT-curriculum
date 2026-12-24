from pathlib import Path
import json
p=Path(__file__).parent
rows=json.loads((p/'lessons.json').read_text())
assert len(rows)==60
(p/'START.html').write_text((p/'template.html').read_text().replace('/*DATA*/',json.dumps(rows,ensure_ascii=False)))
