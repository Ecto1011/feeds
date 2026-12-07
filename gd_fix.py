# Giftdeco feed copy without <price_net>, so FEST uses the gross <price> (MAP) exactly.
import urllib.request, xml.etree.ElementTree as ET
raw = urllib.request.urlopen('https://mirtop.home.pl/towary_grupy_dom.xml', timeout=120).read()
r = ET.fromstring(raw); n = 0
for p in r.findall('product'):
    for e in p.findall('price_net'): p.remove(e)
    n += 1
assert n > 300, n
ET.ElementTree(r).write('giftdeco.xml', encoding='utf-8', xml_declaration=True)
print('products', n)
