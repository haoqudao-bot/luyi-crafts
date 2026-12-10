import json
with open(r'd:\Users\YYJ\Documents\wangzhan\wooden box\luyi-crafts\copied_products.json', 'r', encoding='utf-8') as f:
    products = json.load(f)
print(f'总数: {len(products)}')
for i, p in enumerate(products):
    pid = p['id']
    title = p['title_cn'][:50]
    print(f'{i+1}. {pid} | {title}')
