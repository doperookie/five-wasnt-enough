import json, urllib.request, urllib.parse, pathlib, concurrent.futures
pages = ['Chungking_Express', 'Barbarian_(2022_film)', 'Better_Man_(2024_film)', 'Superbad', 'Love_Will_Tear_Us_Apart_(2021_film)', 'B_for_Busy', 'The_Prestige_(film)', 'Love_in_a_Puff', 'Boyhood_(film)', 'Aftersun', 'Mountains_May_Depart', 'Her_(film)', 'Marriage_Story']
root=pathlib.Path(__file__).resolve().parent
headers={'User-Agent':'PersonalFilmCollection/1.0 (poster retrieval for personal film guide)'}
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=25) as r: return r.read()
def poster(item):
    i,page=item
    try:
        q=urllib.parse.urlencode(dict(action='query',titles=page,prop='pageimages',pithumbsize=600,pilicense='any',redirects=1,format='json'))
        j=json.loads(get('https://en.wikipedia.org/w/api.php?'+q))
        url=next(iter(j['query']['pages'].values()))['thumbnail']['source']
        data=get(url)
        (root/'posters'/f'{i+1}.jpg').write_bytes(data)
        print(page, 'OK')
    except Exception as e: print(page, 'FAILED',e)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool: list(pool.map(poster,enumerate(pages)))
