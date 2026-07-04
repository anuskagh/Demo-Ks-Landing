import re

with open('ref.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Find the start of the hero section
start = html.find('main-mlp-page')
if start == -1: start = 0
end = start + 4000

section = html[start-100:end]
imgs = re.findall(r'<img[^>]+>', section)
for img in imgs:
    print(img)
