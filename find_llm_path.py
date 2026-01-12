import importlib.metadata
for f in importlib.metadata.distribution('crewai').files:
    if str(f).endswith('llm.py'):
        p = importlib.metadata.distribution('crewai').locate_file(f)
        print(p)
        break
