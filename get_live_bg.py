import urllib.request, re
url = 'https://www.kraftshala.com/marketing-launchpad/digital-marketing-course/'
try:
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    html = urllib.request.urlopen(req).read().decode('utf-8')
    match = re.search(r'<div[^>]*class=["\'][^"\']*main-mlp-page[^"\']*["\'][^>]*>.*?<div[^>]*class=["\'][^"\']*lp-hero-text-sec', html, re.DOTALL)
    if match:
        section = match.group(0)
        imgs = re.findall(r'<img[^>]+src=["\']([^"\']+)["\'][^>]*>', section)
        for i, img in enumerate(imgs):
            print(f'IMG {i}: {img}')
except Exception as e:
    print(e)
