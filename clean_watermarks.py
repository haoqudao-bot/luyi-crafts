import os, shutil, json

# 带水印的产品ID（已目视确认）
watermarked_ids = [
    '1601673482211',   # teda.en.alibaba.com
    '1601029928926',   # teda.en.alibaba.com
    '1601867787107',   # TEDA CRAFTS logo
    '1601211031808',   # teda.en.alibaba.com
    '1601785931373',   # Teda crafts orange text
    '1601997918709',   # TEDA CRAFTS logo + Teda text
    '1602006970962',   # TEDA letters watermark
    '1601284696831',   # teda.en.alibaba.com
]

base = r'd:\Users\YYJ\Documents\wangzhan\wooden box\luyi-crafts\public\images\christmas'

removed = 0
for pid in watermarked_ids:
    d = os.path.join(base, pid)
    if os.path.isdir(d):
        shutil.rmtree(d)
        print(f'Removed: {pid}')
        removed += 1
    else:
        print(f'Not found: {pid}')

print(f'\nTotal removed: {removed}')

# 统计剩余christmas产品文件夹
remaining = [d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d))]
print(f'Remaining christmas product folders: {len(remaining)}')
