import os, json

# Read Excel mapping
with open(r'd:\Users\YYJ\Documents\wangzhan\wooden box\luyi-crafts\christmas_products.json', 'r', encoding='utf-8') as f:
    excel_products = json.load(f)

id_to_title = {}
for p in excel_products:
    id_to_title[p['id']] = p['title']

# Chinese to English title mapping (manual translations for quality)
en_titles = {
    '1600406932238': 'Unfinished Round Wooden Christmas Ornament Blanks',
    '1600804664251': 'Laser-Cut Spiral Angel Ornaments',
    '1600805643007': 'Wooden Christmas House Snow Scene',
    '1600813152536': 'Lighted Wooden Village House Advent Calendar',
    '1600816435974': 'Layered Wooden Advent Calendar with Reindeer',
    '1600816500572': 'Laser-Cut Wooden Advent Calendar with Reindeer Topper',
    '1600819527042': 'Merry Christmas Wood Countdown Calendar',
    '1600820875783': 'Laser-Cut Wooden House Lantern Set',
    '1600821484940': 'Nativity Star Wooden Layered Ornament',
    '1600821983923': 'Lighted Wooden Village Scene with Church',
    '1600873857705': 'Personalized Gingerbread Family Ornament',
    '1600881160685': 'Custom Logo Christmas Hanging Bauble Ornaments',
    '1600881225557': '3D Train Scene Wooden Ornament',
    '1600881302579': 'Braille Wooden Sign with Star Cutout',
    '1600889734860': 'Custom Name First Christmas Ornament',
    '1600959667647': 'Dear Santa Wish List Reusable Sign',
    '1600959730335': 'Dear Santa Christmas Wish Sign',
    '1600960687826': 'Happy New Year Wooden Greeting Card',
    '1600987346669': 'Farm Fresh Christmas Tree Red Truck Display',
    '1600995442179': 'Graduation Money Holder Ornament',
    '1602005893007': '3-Layer UV Printed Wooden Christmas Ornament',
    '1602031763412': '3D UV Printed Wooden Christmas House Ornament',
    '1602031986572': 'Laser-Cut Wooden Wedding Coaster Set',
    '1601238068896': '3D Wooden Cottage with Village Scene and LED',
    '1602030719637': 'DIY 3D Big Ben Clock Tower Wooden Puzzle',
    '1602030929198': 'Wooden Advent Calendar Drawer with LED String Lights',
    '1602031716672': '3D UV Printed Wooden Christmas Ornament',
    '1601666022539': '24-Day Wooden Advent Calendar Light Box',
    '1601211075565': 'LED Lighted Wooden Christmas Village Table Decor',
    '1601261776201': '3D Wooden Christmas Village House Puzzle',
    '1602028848987': 'Custom Logo Wooden Christmas Hanging Ornament',
    '1602030350887': 'Multi-Layer Wooden Christmas Village Train Scene',
    '1602030379630': 'LED Animated Wooden Christmas Village with Moving Train',
    '1602030479237': '3D Wooden Village Model with Rotating Train',
    '1602012844278': '3D Layered Laser-Cut Wooden Sleigh Pendant',
    '1602023641658': 'Rustic Wooden Christmas Hanging Ornaments',
    '1602027148871': 'DIY 3D Big Ben Puzzle with LED Lights',
    '1602027237719': '3D Wooden Big Ben Clock Tower Puzzle Kit',
    '1602027678608': 'Wooden Christmas Tree Hanging Ornament',
    '1602027952853': '3D Wooden Puzzle LED Christmas Decor',
    '1602028764167': 'Multi-Layer UV Printed Basswood Christmas Ornament',
    '1602028820965': '3-Layer UV Printed Christmas Tree Ornament',
    '1602028839855': 'Custom Logo Corporate Anniversary Wooden Ornament',
    '1602028841601': 'Snow Church Wooden Hanging Christmas Ornament',
    '1602028897422': 'Multi-Layer Wooden Reindeer Ornament with Red Ribbon',
    '1602028912254': 'Custom Printed Layered Wooden Christmas Pendant',
    '1602026088689': '3D Layered Wooden Dog Christmas Ornament',
    '1602026137430': '3D Layered Wooden Snow House Reindeer Pendant',
    '1602026193091': '3D Layered Wedding Bride Groom Hanging Ornament',
    '1602027464060': 'DIY 3D Big Ben Laser-Cut Puzzle Kit',
    '1601866250911': 'Reusable Wooden Christmas Countdown Tree Calendar',
    '1602023583251': 'Hanging Wooden Christmas Tree Ornaments',
    '1602023724187': 'Traditional Rustic Wooden Christmas Ornaments',
    '1601657816847': '3D Nativity Scene LED Light Wooden Ornament',
    '1601752104236': 'Laser-Cut Wooden Christmas Village Scene',
    '1601307624609': 'LED Lighted Wooden Christmas Train Decoration',
    '1601405581403': 'Wooden Christmas Gift Storage Box',
    '1601447658420': 'Modern Wooden Laser-Cut Christmas Village Scene',
    '1601482404700': 'DIY 3D Wooden Christmas Village with Train UV Printed',
    '1601490759146': '3D Laser-Cut UV Printed Colorful Tree Ornament',
    '1601508004677': 'Multi-Layer Wooden Christmas Tree Ornament 3D Laser-Cut',
    '1602013064350': 'Round Wooden Ornament with Sleigh Gift Design',
    '1601482276788': '3D Wooden Village Scene Mini Train Ornament',
    '1601955120567': 'Multi-Layer UV Printed Wooden Christmas Ornament',
    '1601955242192': '3D Layered Santa and Mrs. Claus Tree Ornament',
    '1602008796554': 'Round Wooden Ornament with Sleigh Gift Tree Design',
    '1602008959167': 'Personalized Round Wooden Santa Ornament UV Printed',
    '1602009346442': 'Round Wooden Dog Ornament Winter Scene Red Ribbon',
    '1601396188913': 'Laser-Cut Wooden Christmas Crafts Ornament',
    '1601307601880': 'LED Wooden Christmas Village with Train',
    '1601396316128': 'Wooden Christmas Village Home Decor Statue',
    '1601593171949': 'Custom Laser-Cut Christmas Ornaments Wholesale',
    '1601673490024': 'Custom Laser-Cut Reindeer Christmas Ornament',
    '1601867726678': 'Layered Wooden Christmas Tree Tabletop Sign',
    '1601876146633': 'DIY Laser-Cut Wooden 3D Christmas Tree Lantern',
    '1601390893531': 'Laser-Cut Wooden Christmas Tree House Pendant',
    '1601394579110': 'Wooden Christmas Village Tabletop Display',
    '1601394772291': 'Wooden Christmas Tree Tabletop Ornament',
    '1601396471539': 'Wooden Christmas Tabletop Craft Decor',
    '1601405735143': 'Wooden Christmas Candle Holder Laser-Cut',
    '1601378341144': '3D Wooden Christmas Tree Hanging Tag Ornament',
    '1601486696993': 'Wooden Advent Calendar with Tree and Red Truck',
    '1601491050590': 'Laser-Cut Wooden Animal Engraved Hanging Ornaments',
    '1601491165221': 'Multi-Layer 3D Wooden Animal Bear Reindeer Ornaments',
    '1601868926957': 'Personalized Family 3D Layered Wooden Tree Ornament',
    '1601869469907': '3D Layered Wooden Family Name Snowball Ornament',
    '1601873698645': 'Custom Wooden New Home House-Shaped Hanging Sign',
    '1601211217698': '3D Wooden Puzzle Christmas Village with LED Light',
    '1601212066851': 'Wooden Christmas Countdown Calendar Ornament',
    '1601406483294': 'Custom Wooden Advent Candle Holder Decor',
    '1602005943742': 'Unfinished Wooden Fairy Door Craft Kit',
    '1602005979399': 'Wooden Christmas Elf Tooth Fairy Door Kit',
    '1601213440920': 'Lighted Wooden Christmas House Decor',
    '1601490370382': 'Laser-Cut Modern Wooden Christmas Village Puzzle',
    '1601516510226': 'Vintage LED Wooden MDF 3D Christmas Decor',
    '1602005283708': '3D Layered Wooden Reindeer Winter Scene Ornament',
    '1602005875677': 'Laser-Cut Wooden Elf Door DIY Craft Kit',
    '1601591491827': '3D LED Wooden Farmhouse Village Ornament Set',
    '1601560106816': 'Wooden Round Rotating Advent Calendar Wall Decor',
}

# Teda independent images (7 unique)
teda_products = [
    {'title': 'LED Christmas Village with Snowman and Reindeer', 'image': '/images/christmas-teda/teda-001/main.jpg'},
    {'title': 'Lighted Wooden Village Arch Scene', 'image': '/images/christmas-teda/teda-002/main.jpg'},
    {'title': 'Christmas Village Arch with Church', 'image': '/images/christmas-teda/teda-003/main.jpg'},
    {'title': 'Advent Calendar with Moving Train Village', 'image': '/images/christmas-teda/teda-004/main.jpg'},
    {'title': 'Lighted Wooden House with Snowman', 'image': '/images/christmas-teda/teda-005/main.jpg'},
    {'title': 'Plywood Christmas House with LED Lights', 'image': '/images/christmas-teda/teda-006/main.jpg'},
    {'title': 'Multi-Tier Christmas Village with Train', 'image': '/images/christmas-teda/teda-007/main.jpg'},
]

# Scan all christmas product folders
base = r'd:\Users\YYJ\Documents\wangzhan\wooden box\luyi-crafts\public\images\christmas'
folders = sorted([d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d))])

products = []
for pid in folders:
    g1 = os.path.join(base, pid, f'{pid}_gallery_01.webp')
    if not os.path.exists(g1):
        continue
    title = en_titles.get(pid, '')
    if not title:
        # fallback: use Chinese title from Excel, translate generically
        cn = id_to_title.get(pid, 'Wooden Christmas Ornament')
        title = f'Wooden Christmas Product {pid[-4:]}'
    products.append({
        'title': title,
        'images': [f'/images/christmas/{pid}/{pid}_gallery_0{i}.webp' for i in range(1, 7)],
        'category': 'alibaba',
    })

# Add teda products
for tp in teda_products:
    products.append({
        'title': tp['title'],
        'image': tp['image'],
        'category': 'teda',
    })

print(f'Total products: {len(products)}')

# Generate Astro data
lines = []
lines.append('const alibabaProducts = [')
for p in products:
    if 'images' in p:
        imgs = ', '.join([f"'{i}'" for i in p['images']])
        lines.append(f"  {{ title: '{p['title']}', images: [{imgs}] }},")
    else:
        lines.append(f"  {{ title: '{p['title']}', image: '{p['image']}' }},")
lines.append('];')

with open(r'd:\Users\YYJ\Documents\wangzhan\wooden box\luyi-crafts\christmas_products_generated.ts', 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))

print('Generated christmas_products_generated.ts')
print(f'Alibaba products: {sum(1 for p in products if "images" in p)}')
print(f'Teda products: {sum(1 for p in products if "image" in p)}')
