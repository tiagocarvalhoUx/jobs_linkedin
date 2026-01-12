import importlib.metadata, re, sys
from pathlib import Path

d = importlib.metadata.distribution('crewai')
root = Path(d.locate_file('.'))
print('crewai root', root)
matches = []
for p in root.rglob('*.py'):
    try:
        s = p.read_text(encoding='utf-8', errors='ignore')
    except Exception:
        continue
    if 'uv' in s or 'run' in s or 'subprocess' in s or "trained_agents_data.pkl" in s:
        if re.search(r"\buv\b|uv\s*\(|\bsubprocess\b|trained_agents_data.pkl|run', 'train'", s):
            matches.append((p, s.count('\n')))

for p,c in matches:
    print('-', p)

print('scanned files:', sum(1 for _ in root.rglob('*.py')))
