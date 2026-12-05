"""Download product photos for a local React demo. Python 3.9+."""
import io
import json
import re
import time
import zipfile
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup
from PIL import Image, ImageOps

PRODUCTS = [
 ('g502-hero', 'Logitech G502 HERO', 'https://www.logitechg.com/en-us/shop/p/g502-hero-gaming-mouse', 'https://cdn.cimri.io/image/1200x1200/logitech-g502-hero-gaming-mouse_281381099.jpg'),
 ('deathadder-v2', 'Razer DeathAdder V2', 'https://www.razer.com/gaming-mice/razer-deathadder-v2', 'https://tcsgrenada.net/image/cache/catalog/img_2_22_22/Razer-DeathAdder-V2-Gaming-Mouse-20K-DPI-Optical-Sensor-2nd-Gen-Faster-Optical-Switch-Chroma-RGB-Lighting-8-Programmable-Buttons-Rubberized-Side-Grips-Ergonomic-Design-1000x1000.jpg'),
 ('g305', 'Logitech G305 LIGHTSPEED', 'https://www.logitechg.com/en-us/shop/p/g305-lightspeed-wireless-gaming-mouse.910-006051', None),
 ('keychron-k2', 'Keychron K2', 'https://www.keychron.com/products/keychron-k2-wireless-mechanical-keyboard', 'https://mks.blr1.cdn.digitaloceanspaces.com/uploads/2021/03/K2-LED_RGB-jpeg.webp'),
 ('rk61', 'Royal Kludge RK61', 'https://rkgamingstore.com/products/rk61-60-percent-keyboard', None),
 ('ak820-pro', 'Ajazz AK820 Pro', 'https://ajazzstore.com/products/ajazz-ak820-pro', None),
 ('lg-24gn60r', 'LG UltraGear 24GN60R', 'https://www.lg.com/pe/monitores/lg-24gn60r-b', 'https://www.lg.com/content/dam/channel/wcms/pe/images/monitores/24gn60r-b_awf_espr_pe_c/gallery/MZ-01.jpg'),
 ('asus-vg27aq', 'ASUS TUF Gaming VG27AQ', 'https://www.asus.com/id/displays-desktops/monitors/tuf-gaming/tuf-gaming-vg27aq/', None),
 ('aoc-24g2sp', 'AOC 24G2SP', 'https://www.aoc.com/id/gaming/monitors/24g2sp', None),
 ('hyperx-cloud-ii', 'HyperX Cloud II', 'https://hyperx.com/products/hyperx-cloud-ii', None),
 ('logitech-g435', 'Logitech G435', 'https://www.logitechg.com/id-id/shop/p/g435-wireless-bluetooth-gaming-headset', None),
 ('blackshark-v2-x', 'Razer BlackShark V2 X', 'https://www.razer.com/gaming-headsets/Razer-BlackShark-V2-X', None),
]
ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'public' / 'images'
SESSION = requests.Session()
SESSION.headers['User-Agent'] = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36'

def get(url, referer=None):
    r = SESSION.get(url, timeout=(8, 20), headers={'Referer': referer} if referer else {})
    r.raise_for_status()
    return r

def image_values(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, list):
        for item in value:
            yield from image_values(item)
    elif isinstance(value, dict):
        yield from image_values(value.get('url', value.get('contentUrl')))

def product_images(node):
    if isinstance(node, list):
        for child in node:
            yield from product_images(child)
    elif isinstance(node, dict):
        typ = node.get('@type', [])
        if typ == 'Product' or (isinstance(typ, list) and 'Product' in typ):
            yield from image_values(node.get('image'))
        for value in node.values():
            if isinstance(value, (list, dict)):
                yield from product_images(value)

def gallery(page):
    response = get(page)
    soup = BeautifulSoup(response.text, 'html.parser')
    for script in soup.select('script[type="application/ld+json"]'):
        try:
            for url in product_images(json.loads(script.get_text())):
                yield urljoin(response.url, url)
        except (ValueError, TypeError):
            pass
    for tag in soup.select('meta[property="og:image"], meta[name="twitter:image"], meta[property="og:image:secure_url"]'):
        if tag.get('content'):
            yield urljoin(response.url, tag['content'])

def search_images(name):
    # Fallback: public image search results; may change or return incorrect matches.
    response = SESSION.get('https://www.bing.com/images/search', params={'q': name + ' product white background', 'form': 'HDRSC3'}, timeout=(8, 20))
    response.raise_for_status()
    soup = BeautifulSoup(response.text, 'html.parser')
    for tag in soup.select('a.iusc[m]')[:12]:
        try:
            data = json.loads(tag['m'])
            if data.get('murl'):
                yield data['murl']
        except (ValueError, KeyError):
            pass

def save_image(url, path, referer=None):
    if not url.startswith(('https://', 'http://')):
        raise ValueError('Not an HTTP URL')
    response = get(url, referer)
    with Image.open(io.BytesIO(response.content)) as im:
        im = ImageOps.exif_transpose(im)
        if min(im.size) < 150:
            raise ValueError('Image too small')
        im.thumbnail((800, 800), Image.Resampling.LANCZOS)
        im = im.convert('RGBA')
        canvas = Image.new('RGB', (800, 800), 'white')
        canvas.paste(im, ((800-im.width)//2, (800-im.height)//2), im)
        canvas.save(path, 'WEBP', quality=88)

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    report = []
    saved = []
    for slug, name, page, direct in PRODUCTS:
        path = OUT / (slug + '.webp')
        print(f'\n{name}', flush=True)
        seen = set()
        found = False
        sources = [('direct', lambda: iter([direct] if direct else [])), ('product page', lambda: gallery(page)), ('search fallback - verify manually', lambda: search_images(name))]
        for method, candidates in sources:
            try:
                for url in candidates():
                    if url in seen: continue
                    seen.add(url)
                    try:
                        save_image(url, path, page)
                        saved.append(path)
                        report.append({'product': name, 'file': f'/images/{path.name}', 'source': url, 'method': method})
                        print('  OK:', path.name, '(' + method + ')', flush=True)
                        found = True
                        break
                    except Exception as e:
                        print('  Candidate failed:', str(e)[:130], flush=True)
            except Exception as e:
                print('  Source failed:', str(e)[:130], flush=True)
            if found: break
        if not found:
            report.append({'product': name, 'status': 'FAILED', 'product_page': page})
            print('  FAILED', flush=True)
        time.sleep(0.5)
    manifest = ROOT / 'image-sources.json'
    manifest.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding='utf-8')
    archive = ROOT / 'products-images.zip'
    with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as z:
        for path in saved:
            z.write(path, path.relative_to(ROOT))
        z.write(manifest, manifest.name)
    print(f'\nDownloaded {len(saved)}/{len(PRODUCTS)} images. ZIP: {archive}')
    print('Check the images and image-sources.json, especially search fallback matches. Respect image usage rights.')
    if len(saved) != len(PRODUCTS):
        print('Some images failed; the ZIP contains only successful downloads.')

if __name__ == '__main__':
    main()
