import json,re,sys
src='/home/user/app/raw/'
ev=[]
for f in ['dc','nova','md']:
    ev+=json.load(open(src+f+'.json'))
seen=set();out=[]
for e in ev:
    base=re.sub(r'[^a-z0-9]+','-',e['title'].lower()).strip('-')[:40]+'-'+e['start'].replace('-','')
    i=base;n=2
    while i in seen: i=f'{base}-{n}';n+=1
    seen.add(i);e['id']=i
    assert e['url'].startswith('https://') or e['url'].startswith('http://'),e
    out.append(e)
out.sort(key=lambda e:(e['start'],e['time'] or '99'))
json.dump({"updated":"2026-12-26","home":{"name":"Union Station","lat":38.8973,"lng":-77.0063},"events":out},open('/home/user/app/events.json','w'),ensure_ascii=False,separators=(',',':'))
food=json.load(open(src+'food.json'))
for f in food: f['id']=re.sub(r'[^a-z0-9]+','-',f['name'].lower()).strip('-')
json.dump(food,open('/home/user/app/food.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(out),len(food))
from collections import Counter
print(Counter(e['area'] for e in out));print(Counter(e['kind'] for e in out))
