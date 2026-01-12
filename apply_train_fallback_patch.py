#!/usr/bin/env python3
"""Patch installed crewai package to fallback to in-process project training when `uv run train` is absent.

Run with the venv Python, e.g.:
& "C:/Users/Casa-PC/AppData/Local/pypoetry/Cache/virtualenvs/jobs-linkedin-mTe-LUqy-py3.12/Scripts/python.exe" apply_train_fallback_patch.py
"""
import os
import sys
import shutil
import re
from datetime import datetime

# Configure target path
venv_base = os.path.join(os.environ['USERPROFILE'], 'AppData', 'Local', 'pypoetry', 'Cache', 'virtualenvs', 'jobs-linkedin-mTe-LUqy-py3.12')
target = os.path.join(venv_base, 'Lib', 'site-packages', 'crewai', 'cli', 'train_crew.py')

print('Target file:', target)
if not os.path.exists(target):
    print('ERROR: target file not found:', target)
    sys.exit(2)

# Backup
bak = target + '.bak.' + datetime.now().strftime('%Y%m%d%H%M%S')
print('Creating backup:', bak)
shutil.copy2(target, bak)

with open(target, 'r', encoding='utf-8') as f:
    s = f.read()

# Locate the uv-run command block
pattern = re.compile(r"cmd\s*=\s*\[.*?\"uv\".*?\].*?subprocess\.run\(\s*cmd\s*,\s*check=\s*True.*?\)", re.S)
match = pattern.search(s)
if not match:
    print('ERROR: Could not find expected uv-run block in file; aborting.')
    sys.exit(3)

orig_block = match.group(0)
print('Found uv-run block (first 200 chars):\n', orig_block[:200])

# Build replacement block
replacement = r"""try:
    subprocess.run(cmd, check=True)
except FileNotFoundError:
    # uv not installed; fallback to running project train() in-process
    try:
        import importlib
        print('Fallback: uv not found, attempting in-process training...')
        mod = importlib.import_module('jobs_linkedin.main')
        train_fn = getattr(mod, 'train', None)
        if train_fn is not None:
            # try to extract iterations from cmd: ['uv','run','train', str(n), ...]
            try:
                n_iters = int(cmd[3])
            except Exception:
                n_iters = 1
            print(f'Calling jobs_linkedin.main.train(n_iterations={n_iters})')
            try:
                train_fn(n_iters)
            except TypeError:
                train_fn(n_iterations=n_iters)
        else:
            # fallback to Crew class
            from jobs_linkedin.crew import JobsLinkedinCrew
            crew = JobsLinkedinCrew().crew()
            try:
                n_iters = int(cmd[3])
            except Exception:
                n_iters = 1
            crew.train(n_iterations=n_iters)
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise
"""

new_s = s[:match.start()] + replacement + s[match.end():]

# Write patched file
with open(target, 'w', encoding='utf-8') as f:
    f.write(new_s)

print('Patched successfully. Original backed up to', bak)
print('Please run `crewai train -n 1` (or your usual command) to verify.')
