import requests,sys,time,json
S=requests.Session();S.headers['User-Agent']='paper-collage-video-research/1.0'
for q in sys.argv[1:]:
    for api in ('https://commons.wikimedia.org/w/api.php','https://en.wikipedia.org/w/api.php'):
        r=S.get(api,params={'action':'query','format':'json','list':'search','srnamespace':6,'srlimit':8,'srsearch':q},timeout=60).json()
        res=[x['title'] for x in r.get('query',{}).get('search',[])]
        if res: break
        time.sleep(2)
    print('##',q,'|',r.get('error',{}).get('code',''));[print('  ',t) for t in res]
    time.sleep(2)
