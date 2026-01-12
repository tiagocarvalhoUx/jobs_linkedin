#!/usr/bin/env python3
"""Print path and relevant lines from crewai.cli.train_crew to inspect external spawns."""
import importlib, inspect, traceback

try:
    m = importlib.import_module('crewai.cli.train_crew')
    print('FILE:', getattr(m, '__file__', 'unknown'))
    src = inspect.getsource(m)
    print('\nRelevant lines containing uv/subprocess/run/train:')
    for i, line in enumerate(src.splitlines(), start=1):
        if 'uv' in line or 'subprocess' in line or 'run(' in line or 'train' in line.lower():
            print(f'{i}: {line}')
except Exception as e:
    print('ERROR importing/inspecting crewai.cli.train_crew:', e)
    traceback.print_exc()
