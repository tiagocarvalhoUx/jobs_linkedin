import importlib.metadata, shutil
from pathlib import Path

dist = importlib.metadata.distribution('crewai')
for f in dist.files:
    if str(f).endswith('cli/train_crew.py'):
        p = dist.locate_file(f)
        break
else:
    raise SystemExit('train_crew.py not found')

p = Path(p)
backup = p.with_suffix('.py.bak')
shutil.copy2(p, backup)
print('Backup created at', backup)

s = p.read_text(encoding='utf-8')
old = "    command = [\"uv\", \"run\", \"train\", str(n_iterations), filename]\n"
if old not in s:
    print('expected pattern not found; aborting')
    raise SystemExit(1)

insert = "    # Ensure the 'uv' CLI is available before attempting to run it\n    import shutil as _shutil\n    if _shutil.which('uv') is None:\n        raise RuntimeError(\"The 'uv' program is not found on PATH. Install it via 'pip install uv' or ensure it's available.\")\n\n"

s2 = s.replace(old, insert + old, 1)
p.write_text(s2, encoding='utf-8')
print('Patched', p)
