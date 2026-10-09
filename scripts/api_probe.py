#!/usr/bin/env python3
"""
接口探测脚本：用你自己的登录 token，批量请求需要登录的「查询类」接口，保存真实返回结构，供前端对照写代码。

用法（在项目根目录）：
    API_TOKEN='登录返回的 tokenInfo.tokenValue' python3 scripts/api_probe.py

说明：
  - 只发 GET 请求，不调用任何会修改数据的接口（购买、转赠、寄售、发帖、关注等一律跳过）
  - token 只从环境变量读取，不写入任何文件
  - 结果保存到 docs/api/samples/<接口名>.json；手机号、身份证、姓名、账户号、token 等敏感字段自动打码
  - 跳过与设计稿无关的模块（矿机、代币、抽奖、夺宝、合成、游戏、微信小程序）
"""
import json, os, re, sys, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOC = os.path.join(ROOT, 'docs/api/openapi.json')
OUT = os.path.join(ROOT, 'docs/api/samples')
# 默认用后端 2026-10-09 提供的测试地址；原环境 http://115.159.226.64/prod-api 可用 API_BASE 指定
BASE = os.environ.get('API_BASE', 'http://10.239.158.40:8099')
TOKEN = os.environ.get('API_TOKEN', '').strip()

SKIP_PREFIX = ('/api/miner', '/api/token', '/api/cardDraw', '/api/group', '/api/synthesis', '/test', '/api/game', '/api/wx')
# 名称看起来是 GET 但会产生副作用的接口，一律不调
SKIP_PATHS = {'/api/user/openWallet', '/api/user/claimDiamond', '/api/miner/reward/claim'}
# 敏感字段：值打码
SENSITIVE = re.compile(r'(phone|mobile|idcard|id_card|realname|real_name|accountno|account_no|bindagreement|token|password|address|bankcard|email)', re.I)


def mask(v):
    s = str(v)
    if len(s) <= 4:
        return '***'
    return s[:2] + '*' * (len(s) - 4) + s[-2:]


def scrub(obj):
    """递归打码敏感字段，保留结构和字段类型"""
    if isinstance(obj, dict):
        return {k: (mask(v) if SENSITIVE.search(k) and isinstance(v, (str, int, float)) and v != '' else scrub(v)) for k, v in obj.items()}
    if isinstance(obj, list):
        return [scrub(x) for x in obj[:3]]  # 列表只保留前 3 条
    return obj


def main():
    if not TOKEN:
        print('请先设置环境变量 API_TOKEN（登录接口返回的 tokenInfo.tokenValue）')
        sys.exit(1)
    os.makedirs(OUT, exist_ok=True)
    paths = json.load(open(DOC, encoding='utf-8'))['paths']
    summary = []
    for p, methods in paths.items():
        if 'get' not in methods or p.startswith(SKIP_PREFIX) or p in SKIP_PATHS:
            continue
        op = methods['get']
        name = op.get('summary') or p
        query, path = {}, p
        for prm in op.get('parameters', []):
            ex = prm.get('example')
            if prm.get('in') == 'query' and ex is not None:
                query[prm['name']] = ex
            if prm.get('in') == 'path':
                path = path.replace('{%s}' % prm['name'], str(ex if ex is not None else 1))
        url = BASE + path + ('?' + urllib.parse.urlencode(query) if query else '')
        req = urllib.request.Request(url, headers={'Authorization': TOKEN})
        try:
            body = json.loads(urllib.request.urlopen(req, timeout=15).read().decode('utf-8'))
            code, msg = str(body.get('code')), body.get('msg', '')
        except Exception as e:
            body, code, msg = {'error': str(e)}, 'EXC', str(e)[:60]
        fname = re.sub(r'[^\w一-龥-]+', '_', p.strip('/'))
        with open(os.path.join(OUT, fname + '.json'), 'w', encoding='utf-8') as f:
            json.dump({'name': name, 'path': p, 'query': query, 'code': code, 'msg': msg, 'response': scrub(body)}, f, ensure_ascii=False, indent=2)
        summary.append((code, name, p, msg))
        print(f'{code:>4}  {name}  {p}  {msg}')
    with open(os.path.join(OUT, '_summary.txt'), 'w', encoding='utf-8') as f:
        for code, name, p, msg in summary:
            f.write(f'{code}\t{name}\t{p}\t{msg}\n')
    ok = sum(1 for s in summary if s[0] == '200')
    print(f'\n完成：{len(summary)} 个接口，成功 {ok} 个。结果在 docs/api/samples/（敏感字段已打码），告诉 Claude「跑完了」即可。')


if __name__ == '__main__':
    main()
