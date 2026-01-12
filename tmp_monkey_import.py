import dotenv, traceback
print('dotenv', getattr(dotenv,'__version__','unknown'))

def noop(*a, **k):
    print('noop load_dotenv called')
    return None

# monkeypatch load_dotenv
dotenv.load_dotenv = noop

try:
    import crewai
    print('CREWAI IMPORTED OK')
except Exception:
    traceback.print_exc()
