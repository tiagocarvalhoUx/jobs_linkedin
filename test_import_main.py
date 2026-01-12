import traceback, sys, os
print('cwd', os.getcwd())
print('sys.path[0]', sys.path[0])
# Ensure src/ is on sys.path for package imports using src layout
sys.path.insert(0, os.path.join(os.getcwd(), 'src'))
print('sys.path[0] after insert', sys.path[0])
try:
    import jobs_linkedin.main
    print('Import of project main succeeded')
except Exception:
    traceback.print_exc()
