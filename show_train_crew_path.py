import importlib
try:
    m = importlib.import_module('crewai.cli.train_crew')
    print(m.__file__)
except Exception as e:
    print('ERROR', e)
