import importlib, inspect
mod = importlib.import_module('crewai.cli.train_crew')
src = inspect.getsource(mod)
print('\n'.join(src.splitlines()[:400]))
