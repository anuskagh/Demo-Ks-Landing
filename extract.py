import re

with open('ref.html', 'r', encoding='utf-8') as f:
    html = f.read()

hero_start = html.find('<div class="lp-hero-sect">')
if hero_start != -1:
    print(html[hero_start:hero_start+1500])
else:
    print("No lp-hero-sect found")
