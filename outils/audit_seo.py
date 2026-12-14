import re, sys, json, html, urllib.request, urllib.parse, ssl
from html.parser import HTMLParser
BASE='https://360fwi972.com/'
UA={'User-Agent':'Mozilla/5.0 (compatible; audit-360fwi)'}
def get(u, method='GET'):
    req=urllib.request.Request(u, headers=UA, method=method)
    class NoRedir(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,*a,**k): return None
    op=urllib.request.build_opener(NoRedir)
    try:
        r=op.open(req, timeout=20); return r.status, dict(r.headers), r.read().decode('utf-8','replace') if method=='GET' else ''
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), ''
    except Exception as e:
        return 0, {}, str(e)
class P(HTMLParser):
    def __init__(s): super().__init__(); s.t=[]; s.intitle=False; s.title=''; s.h=[]; s.cur=None
    def handle_starttag(s,tag,a):
        a=dict(a); s.t.append((tag,a))
        if tag=='title': s.intitle=True
        if tag in ('h1','h2'): s.cur=[tag,'']
    def handle_endtag(s,tag):
        if tag=='title': s.intitle=False
        if s.cur and tag==s.cur[0]: s.h.append(tuple(s.cur)); s.cur=None
    def handle_data(s,d):
        if s.intitle: s.title+=d
        if s.cur: s.cur[1]+=d
st,_,sm=get(BASE+'sitemap.xml')
urls=re.findall(r'<loc>(.*?)</loc>',sm)
print('SITEMAP',st,len(urls),'URL')
st,_,rb=get(BASE+'robots.txt'); print('ROBOTS',st,repr(rb[:300]))
seen=set(); links=set(); report={}
for u in urls:
    st,h,body=get(u)
    p=P(); p.feed(body)
    metas={ (a.get('name') or a.get('property') or ''):a.get('content','') for t,a in p.t if t=='meta'}
    lk=[a for t,a in p.t if t=='link']
    canon=[a.get('href') for a in lk if a.get('rel')=='canonical']
    alts=[a.get('hreflang')+'='+a.get('href') for a in lk if a.get('rel')=='alternate' and a.get('hreflang')]
    imgs=[a for t,a in p.t if t=='img']
    noalt=[a.get('src') for a in imgs if not a.get('alt')]
    htmllang=[a.get('lang') for t,a in p.t if t=='html']
    h1=[re.sub(r'\s+',' ',x[1]).strip() for x in p.h if x[0]=='h1']
    jl=re.findall(r'<script type="application/ld\+json">(.*?)</script>',body,re.S)
    jerr=[]
    for j in jl:
        try: json.loads(j)
        except Exception as e: jerr.append(str(e)[:60])
    for t,a in p.t:
        if t=='a' and a.get('href'): links.add(urllib.parse.urljoin(u,a['href']).split('#')[0])
        if t in('img','source','video') and (a.get('src') or a.get('poster')):
            for k in ('src','poster'):
                if a.get(k) and '${' not in a[k]: links.add(urllib.parse.urljoin(u,a[k]))
        if t=='link' and a.get('href') and a.get('rel') in ('icon','apple-touch-icon','stylesheet','manifest'): links.add(urllib.parse.urljoin(u,a['href']))
    for k in ('og:image','twitter:image'):
        if metas.get(k): links.add(urllib.parse.urljoin(u,metas[k]))
    title=html.unescape(p.title.strip())
    d=metas.get('description','')
    print('\n==',u,'HTTP',st)
    print('  lang=',htmllang,' title(%d)='%len(title),title)
    print('  description(%d)='%len(d),d[:170])
    print('  h1 x%d'%len(h1),h1[:3])
    print('  canonical=',canon,' robots=',metas.get('robots'),' viewport=',bool(metas.get('viewport')))
    print('  hreflang=',alts)
    print('  og:title=',bool(metas.get('og:title')),' og:description=',bool(metas.get('og:description')),' og:image=',metas.get('og:image'),' og:url=',metas.get('og:url'),' twitter:card=',metas.get('twitter:card'))
    print('  images',len(imgs),'sans alt:',noalt[:6])
    print('  json-ld',len(jl),'erreurs',jerr)
    print('  mots ~',len(re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>|<style.*?</style>','',body,flags=re.S)).split()))
print('\n== LIENS / RESSOURCES', len(links))
bad=[]
for l in sorted(links):
    if not l.startswith('http'): continue
    if '360fwi972.com' in l:
        st,h,_=get(l,'HEAD')
        if st!=200: bad.append((st,l,h.get('Location','')))
    else:
        pass
print('internes en erreur/redirect:',bad if bad else 'aucun')
ext=sorted(l for l in links if l.startswith('http') and '360fwi972.com' not in l)
print('externes:',ext)
