import requests,re,json,concurrent.futures as F
W='fish bed cat cup hot book about tea car door moon bird day time boy house home ear chair tour pen bad ten dog key go five van think this sun zoo shoe vision hat cheese job map nose sing leg red water yes light rice sheep wine like life sip she very berry pay bay cap cab wife white why price bat bet back bag'.split()
UA={'User-Agent':'edu-video-tool/1.0'}
def api(h,**p):
    import time
    for k in range(25):
        r=requests.get(f'https://{h}/w/api.php',params=dict(p,format='json'),headers=UA,timeout=30)
        if r.ok:return r.json()
        time.sleep(int(r.headers.get('retry-after') or 0)+15)
    r.raise_for_status()
R={}
for k in range(0,len(W),50):
    j=api('en.wiktionary.org',action='query',titles='|'.join(W[k:k+50]),prop='revisions',rvprop='content',rvslots='main')
    for p in j['query']['pages'].values():
        t=p['revisions'][0]['slots']['main']['*'];en=t[t.find('==English=='):];m=re.search(r'\n==[^=]',en[5:]);en=en[:m.start()+5] if m else en
        R[p['title']]=dict(ipa=re.findall(r'\{\{IPA\|en[^\n]*',en)[:4],au=re.findall(r'\{\{audio\|en\|([^|}]+)',en))
fs=[f for r in R.values() for f in r['au']]
L={}
for k in range(0,len(fs),40):
    j=api('commons.wikimedia.org',action='query',titles='|'.join('File:'+f for f in fs[k:k+40]),prop='imageinfo',iiprop='url|extmetadata')
    for p in j['query']['pages'].values():
        if 'imageinfo' in p:
            e=p['imageinfo'][0];x=e['extmetadata'];L[p['title'][5:]]=dict(url=e['url'],lic=x.get('LicenseShortName',{}).get('value'),by=re.sub('<.*?>','',x.get('Artist',{}).get('value','')).strip()[:40])
json.dump(dict(R=R,L=L),open('tu.json','w'),ensure_ascii=False)
for w in W:
    r=R[w]
    print(w,'|',' ; '.join(x[:90] for x in r['ipa'][:2]),'|',[(f,L.get(f[0].upper()+f[1:],{}).get('lic'),L.get(f[0].upper()+f[1:],{}).get('by')) for f in r['au'] if re.search('uk|gb|Southern|London|British',f,re.I)][:4])
