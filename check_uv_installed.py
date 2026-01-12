import importlib.metadata as md
found=False
for dist in md.distributions():
    name = dist.metadata.get('Name','')
    if name.lower() == 'uv':
        print('uv installed', name, dist.version)
        found=True
print('found', found)
