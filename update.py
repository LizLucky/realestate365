import urllib.request, urllib.parse, xml.etree.ElementTree as ET, json, datetime, pathlib
q=urllib.parse.urlencode({'q':'부동산 국토교통부 OR 재건축 OR 전세 OR 양도세 when:7d','hl':'ko','gl':'KR','ceid':'KR:ko'})
url='https://news.google.com/rss/search?'+q
req=urllib.request.Request(url,headers={'User-Agent':'RealEstate365/1.0'})
with urllib.request.urlopen(req,timeout=30) as r: root=ET.fromstring(r.read())
items=[]
for i in root.findall('./channel/item')[:30]:
    link=i.findtext('link','')
    if link.startswith('https://'):
        items.append({'title':i.findtext('title',''),'url':link,'date':i.findtext('pubDate',''),'source':i.findtext('source','')})
if not items: raise RuntimeError('No news returned; preserving existing file')
pathlib.Path('news.json').write_text(json.dumps({'updated':datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec='minutes'),'items':items},ensure_ascii=False,indent=2),encoding='utf-8')
