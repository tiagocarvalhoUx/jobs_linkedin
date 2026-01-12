import importlib.metadata, shutil
from pathlib import Path

# Locate train_crew.py in installed crewai
dist = importlib.metadata.distribution('crewai')
for f in dist.files:
    if str(f).endswith('cli/train_crew.py'):
        p = dist.locate_file(f)
        break
else:
    raise SystemExit('train_crew.py not found')

p = Path(p)
backup = p.with_suffix('.py.bak2')
shutil.copy2(p, backup)
print('Backup created at', backup)

s = p.read_text(encoding='utf-8')
old = "    import shutil as _shutil\n    if _shutil.which('uv') is None:\n        raise RuntimeError(\"The 'uv' program is not found on PATH. Install it via 'pip install uv' or ensure it's available.\")\n\n"
if old not in s:
    print('expected guard not found; aborting')
    raise SystemExit(1)

new_block = (
    "    import shutil as _shutil, importlib as _importlib, sys as _sys\n"
    "    if _shutil.which('uv') is None:\n"
    "        # Fallback: try to run the project's train function directly in-process\n"
    "        try:\n"
    "            mod = _importlib.import_module('jobs_linkedin.main')\n"
    "            _old_argv = _sys.argv[:]\n"
    "            _sys.argv = ['', str(n_iterations)]\n"
    "            mod.train()\n"
    "            _sys.argv = _old_argv\n"
    "            return\n"
    "        except Exception as _e:\n"
    "            raise RuntimeError(\"'uv' not found and fallback train failed: %s\" % _e)\n\n"
)

s2 = s.replace(old, new_block, 1)
p.write_text(s2, encoding='utf-8')
print('Patched', p)
