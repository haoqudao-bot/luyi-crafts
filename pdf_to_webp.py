import fitz  # PyMuPDF
import os
from PIL import Image, ImageDraw, ImageFont
import io

pdf_dir = r'E:\木制品\公司资料'
out_dir = r'd:\Users\YYJ\Documents\wangzhan\wooden box\luyi-crafts\public\images\certifications'
os.makedirs(out_dir, exist_ok=True)

# PDF文件名到网站用文件名的映射
pdf_map = {
    'ISO9001 QUA-EN(1).pdf': 'iso-9001-en.webp',
    'ISO9001 QUA-CN(1).pdf': 'iso-9001-cn.webp',
    'ISO14001 EUa-EN(1).pdf': 'iso-14001-en.webp',
    'ISO14001 EUa-CN(1).pdf': 'iso-14001-cn.webp',
    'ISO 45001 S0a-EN(1).pdf': 'iso-45001-en.webp',
    'ISO45001 S0a-CN(1).pdf': 'iso-45001-cn.webp',
    'ISO50001（英文版）.pdf': 'iso-50001-en.webp',
    'ISO50001（中文版）.pdf': 'iso-50001-cn.webp',
    'ISO22000 曹县鲁艺广发工艺品有限公司 FSMS 初- BD.pdf': 'iso-22000.webp',
}

# 额外处理：ISO 22000 英文版（PDF第2页）
extra_jobs = [
    ('ISO22000 曹县鲁艺广发工艺品有限公司 FSMS 初- BD.pdf', 'iso-22000-en.webp', 1),
]

def add_watermark(img, text="woodcraftsfactory.com"):
    """Add diagonal semi-transparent watermark across image"""
    overlay = Image.new('RGBA', img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    w, h = img.size
    try:
        font = ImageFont.truetype("arial.ttf", max(20, w // 22))
    except:
        font = ImageFont.load_default()
    
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    
    # 水印 tile：两行文字错开排列
    tile_w = int(tw * 1.6)
    tile_h = int(th * 3.5)
    tile = Image.new('RGBA', (tile_w, tile_h), (0, 0, 0, 0))
    tile_draw = ImageDraw.Draw(tile)
    # alpha=55，既清晰又不挡文字
    tile_draw.text((10, 5), text, fill=(120, 120, 120, 90), font=font)
    tile_draw.text((tile_w // 2, int(th * 1.8)), text, fill=(120, 120, 120, 90), font=font)
    
    # 旋转 -25 度
    tile_rotated = tile.rotate(-25, resample=Image.BICUBIC, expand=True)
    
    tw2, th2 = tile_rotated.size
    for y in range(-th2, h + th2, th2):
        for x in range(-tw2, w + tw2, tw2):
            overlay.paste(tile_rotated, (x, y), tile_rotated)
    
    img = img.convert('RGBA')
    img = Image.alpha_composite(img, overlay)
    return img.convert('RGB')

results = []
for pdf_name, out_name in pdf_map.items():
    pdf_path = os.path.join(pdf_dir, pdf_name)
    if not os.path.exists(pdf_path):
        print(f'SKIP: {pdf_name} not found')
        continue
    
    try:
        doc = fitz.open(pdf_path)
        # ISO 22000 英文版在第2页，其他证书用第1页
        page_idx = 1 if 'ISO22000' in pdf_name and 'EN' in out_name else 0
        if page_idx >= len(doc):
            page_idx = 0
        page = doc[page_idx]
        mat = fitz.Matrix(2, 2)
        pix = page.get_pixmap(matrix=mat)
        
        # Convert to PIL Image
        img_data = pix.tobytes("png")
        img = Image.open(io.BytesIO(img_data)).convert('RGB')
        
        # Add watermark
        img = add_watermark(img)
        
        # Resize to max width 800
        if img.width > 800:
            ratio = 800 / img.width
            img = img.resize((800, int(img.height * ratio)), Image.LANCZOS)
        
        # Save as webp with lower quality
        out_path = os.path.join(out_dir, out_name)
        img.save(out_path, 'WEBP', quality=75)
        size_kb = os.path.getsize(out_path) / 1024
        print(f'OK: {pdf_name} -> {out_name} ({img.width}x{img.height}, {size_kb:.0f}KB)')
        results.append(out_name)
        doc.close()
    except Exception as e:
        print(f'ERROR: {pdf_name}: {e}')

print(f'\nTotal: {len(results)} certifications processed')

# 处理额外任务（多页PDF的指定页）
for pdf_name, out_name, page_idx in extra_jobs:
    pdf_path = os.path.join(pdf_dir, pdf_name)
    if not os.path.exists(pdf_path):
        print(f'SKIP extra: {pdf_name} not found')
        continue
    try:
        doc = fitz.open(pdf_path)
        if page_idx >= len(doc):
            page_idx = 0
        page = doc[page_idx]
        mat = fitz.Matrix(2, 2)
        pix = page.get_pixmap(matrix=mat)
        img_data = pix.tobytes("png")
        img = Image.open(io.BytesIO(img_data)).convert('RGB')
        img = add_watermark(img)
        if img.width > 800:
            ratio = 800 / img.width
            img = img.resize((800, int(img.height * ratio)), Image.LANCZOS)
        out_path = os.path.join(out_dir, out_name)
        img.save(out_path, 'WEBP', quality=75)
        size_kb = os.path.getsize(out_path) / 1024
        print(f'OK extra: {pdf_name} p{page_idx+1} -> {out_name} ({img.width}x{img.height}, {size_kb:.0f}KB)')
        doc.close()
    except Exception as e:
        print(f'ERROR extra: {pdf_name}: {e}')
