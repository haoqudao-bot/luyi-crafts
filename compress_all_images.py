import os
from PIL import Image

img_dir = r'd:\Users\YYJ\Documents\wangzhan\wooden box\luyi-crafts\public\images'
MAX_WIDTH = 1200
QUALITY = 80

converted = []
compressed = []
skipped = []

for root, dirs, files in os.walk(img_dir):
    for f in files:
        ext = f.lower()
        if not (ext.endswith('.jpg') or ext.endswith('.jpeg') or ext.endswith('.png') or ext.endswith('.webp')):
            continue
        
        fpath = os.path.join(root, f)
        fsize = os.path.getsize(fpath)
        
        try:
            img = Image.open(fpath)
            img = img.convert('RGB')
            
            # 缩小超大图
            if img.width > MAX_WIDTH:
                ratio = MAX_WIDTH / img.width
                img = img.resize((MAX_WIDTH, int(img.height * ratio)), Image.LANCZOS)
            
            # 输出webp路径
            webp_name = os.path.splitext(f)[0] + '.webp'
            webp_path = os.path.join(root, webp_name)
            
            img.save(webp_path, 'WEBP', quality=QUALITY)
            new_size = os.path.getsize(webp_path)
            
            if ext.endswith('.webp'):
                if new_size < fsize * 0.9:
                    compressed.append((f, fsize, new_size))
                else:
                    skipped.append((f, fsize, new_size))
            else:
                converted.append((f, webp_name, fsize, new_size))
                # 删除原图（jpg/png）
                os.remove(fpath)
                
        except Exception as e:
            skipped.append((f, 0, 0, str(e)))

print(f'=== Converted jpg/png -> webp: {len(converted)} files ===')
for orig, webp, old, new in converted[:20]:
    print(f'  {orig} ({old//1024}KB) -> {webp} ({new//1024}KB)')
if len(converted) > 20:
    print(f'  ... and {len(converted)-20} more')

print(f'\n=== Re-compressed webp (saved space): {len(compressed)} files ===')
total_saved = sum(old - new for _, old, new in compressed)
print(f'  Total saved: {total_saved//1024}KB ({total_saved//1024//1024}MB)')

print(f'\n=== Skipped (not worth compressing / error): {len(skipped)} files ===')
for item in skipped[:10]:
    print(f'  {item}')
