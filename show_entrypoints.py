import importlib.metadata as md
for ep in md.distribution('crewai').entry_points:
    print('name=', ep.name, 'group=', ep.group, 'value=', ep.value)
print('--- console_scripts ---')
for ep in md.entry_points().select(group='console_scripts'):
    if ep.name == 'crewai':
        print('crewai console script ->', ep.module, ep.attr, ep.value)
        break
else:
    print('crewai console script not found')
