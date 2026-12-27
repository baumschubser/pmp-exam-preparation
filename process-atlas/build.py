"""Run python build.py with Markdown installed to refresh the offline atlas."""
import json, re
from pathlib import Path
from markdown import markdown

root = Path(__file__).resolve().parent
items = {}
aliases = dict(pair.split() for pair in """data-represenation data-representation
expert-judgement expert-judgment
organizational-procedures-assets organizational-process-assets
quality-report quality-reports
resource-structure-breakdown resource-breakdown-structure
sprint-reviews sprint-review
duration-estimates duration-estimate
estimation-techniques estimation-technique
project-calendars project-calendar
resource-requirement resource-requirements
what-if-analysis what-if-scenario-analysis
work-package-esimations work-package-estimations""".splitlines())

def item(key):
    key = aliases.get(key,key)
    return items.setdefault(key,dict(id=key,name=key.replace('-',' ').title(),body='',children=[]))

for path in sorted((root.parent/'data').rglob('*.md')):
    _,meta,body = path.read_text().split('---',2)
    fields = dict(re.findall(r'^([\w-]+): *(.*)$',meta,re.M))
    record = item(fields['id'].strip())
    record['name'] = fields['name'].strip()
    body = body.strip()
    body = re.sub(r'(?m)(^[^*\-\n].*\n)(?=[*-] )',r'\1\n',body)
    html = markdown(body,extensions=['tables','nl2br'])
    if html and html not in record['body']:
        record['body'] += html
    if 'domain' not in fields:
        record['kind'] = fields['type'].strip().capitalize()
        continue
    record.update(domain=fields['domain'],phase=int(fields['focus-area'][0]),groups=[[],[],[]])
    # Read indentation directly because some list markers lack a following space.
    for line in meta.splitlines():
        if line.strip() in ('inputs:', 'tools_and_techniques:', 'outputs:'):
            group = ('inputs:', 'tools_and_techniques:', 'outputs:').index(line.strip())
            stack = []
        match = re.fullmatch(r'( +)- *([^:]+):?',line.rstrip())
        if not match:
            continue
        indent = len(match[1])
        key = match[2].replace(' ','-')
        while stack and stack[-1][0] >= indent:
            stack.pop()
        if key != 'updates':
            entry = item(key)
            key = entry['id']
            if stack and stack[-1][1]!='updates':
                parent = item(stack[-1][1])
                if key not in parent['children']:
                    parent['children'].append(key)
            update = any(k=='updates' for _,k in stack) or key.endswith('-updates')
            record['groups'][group].append([key,sum(k!='updates' for _,k in stack),update])
        stack.append((indent,key))

for k,base in [('enterprise-environmental-factor','enterprise-environmental-factors'),('organizational-process-asset','organizational-process-assets'),('project-document','project-documents'),('project-management-plan','project-management-plan'),('activity-list','activity-list'),('assumption-log','assumption-log'),('lessons-learned','lessons-learned-register')]:
    item(k+'-updates')['base']=base
assert all(all(p['groups']) for p in items.values() if 'domain' in p)
data=json.dumps(items,ensure_ascii=False).replace('</','<\\/')
(root/'index.html').write_text((root/'atlas.template').read_text().replace('__DATA__',data))
