#!/usr/bin/env python3
"""
接口字段速查：从 docs/api/openapi.json 打印接口的参数、请求体，以及写在接口说明里的 Java 字段注释
用法：python3 scripts/api_fields.py /api/user/getUserInfo /api/post/list ...
"""
import json, re, sys, os

DOC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'docs/api/openapi.json')
P = json.load(open(DOC, encoding='utf-8'))['paths']


def clean(c):
    return re.sub(r'\s*\*\s*', ' ', c).strip()


for p in sys.argv[1:]:
    if p not in P:
        print('== 未找到', p)
        continue
    for m, o in P[p].items():
        print('=====', m.upper(), p, o.get('summary'))
        for prm in o.get('parameters', []):
            if prm.get('in') != 'header':
                print('  参数', prm.get('in'), prm.get('name'), '必填' if prm.get('required') else '', '|', prm.get('description', ''), '| 示例', prm.get('example'))
        rb = o.get('requestBody')
        if rb:
            for ct, c in rb.get('content', {}).items():
                for k, v in c.get('schema', {}).get('properties', {}).items():
                    print('  请求体', k, v.get('type'), '|', v.get('title') or v.get('description', ''))
                if c.get('example'):
                    print('  请求体示例', json.dumps(c.get('example'), ensure_ascii=False))
        d = (o.get('description') or '').strip()
        fields = re.findall(r'/\*\*(.*?)\*/\s*(?:@[^\n]*\n\s*)*private\s+([\w<>, ]+)\s+(\w+);', d, re.S)
        if fields:
            for c, t, n in fields:
                print('  字段', n.ljust(22), t.ljust(16), clean(c)[:80])
        elif d:
            print('  说明', d[:400].replace('\n', ' '))
