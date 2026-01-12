import importlib.metadata, shutil, io
from pathlib import Path

dist = importlib.metadata.distribution('crewai')
llm_path = None
for f in dist.files:
    if str(f).endswith('llm.py'):
        llm_path = dist.locate_file(f)
        break

if not llm_path:
    print('llm.py not found')
    raise SystemExit(1)

llm_path = Path(llm_path)
backup = llm_path.with_suffix('.py.bak')
shutil.copy2(llm_path, backup)
print('Backup created at', backup)

s = llm_path.read_text(encoding='utf-8')
old = 'load_dotenv()'
if old not in s:
    print('No direct load_dotenv() call found; printing nearby lines for inspection:')
    # print 30 lines around where load_dotenv might be
    for i, line in enumerate(s.splitlines()[:200], 1):
        print(i, line)
    raise SystemExit(1)

new = "try:\n    load_dotenv()\nexcept Exception:\n    pass"
s2 = s.replace(old, new, 1)
llm_path.write_text(s2, encoding='utf-8')
print('Patched', llm_path)
