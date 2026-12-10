import os

# Read the generated TS data
with open(r'd:\Users\YYJ\Documents\wangzhan\wooden box\luyi-crafts\christmas_products_generated.ts', 'r', encoding='utf-8') as f:
    ts_data = f.read()

# Read current index.astro
with open(r'd:\Users\YYJ\Documents\wangzhan\wooden box\luyi-crafts\src\pages\wooden-christmas-ornaments\index.astro', 'r', encoding='utf-8') as f:
    astro_content = f.read()

# Find the frontmatter section (between ---)
parts = astro_content.split('---')
frontmatter = parts[1]
rest = '---'.join(parts[2:])

# Build new frontmatter: replace everything from "// 老站20个" to "const products = ..."
import re
# Find where product data starts and ends
start_marker = '// 老站20个精选阿里图产品'
end_marker = 'const products = [...existingProducts, ...tedaUniqueProducts];'

start_idx = frontmatter.find(start_marker)
end_idx = frontmatter.find(end_marker)

if start_idx == -1 or end_idx == -1:
    print(f'ERROR: markers not found. start={start_idx}, end={end_idx}')
else:
    end_idx += len(end_marker)
    
    # New product section
    new_products_section = f"""// 106个产品（99个阿里独立图 + 7个Teda独立图，全部无水印）
const alibabaProducts = [
{ts_data.replace('const alibabaProducts = [', '').replace('];', '').strip()}
];

const products = alibabaProducts;"""

    new_frontmatter = frontmatter[:start_idx] + new_products_section + frontmatter[end_idx:]
    
    # Write new file
    new_content = '---' + new_frontmatter + '---' + rest
    with open(r'd:\Users\YYJ\Documents\wangzhan\wooden box\luyi-crafts\src\pages\wooden-christmas-ornaments\index.astro', 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print('Updated index.astro successfully')
    print(f'New frontmatter length: {len(new_frontmatter)} chars')
