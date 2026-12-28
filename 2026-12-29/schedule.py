import json, os, urllib.request
from pathlib import Path
from datetime import datetime

ROOT=Path('/home/ubuntu/forest_carousel/2026-12-29')
content=json.loads((ROOT/'content.json').read_text())
API='https://api.buffer.com/graphql'
key=[l.split('=',1)[1].strip().strip('"\'') for l in Path.home().joinpath('.hermes/.env').read_text().splitlines() if l.startswith('BUFFER_API_KEY=')][0]

def call(query, variables=None):
    req=urllib.request.Request(API,data=json.dumps({'query':query,'variables':variables or {}}).encode(),headers={'Content-Type':'application/json','Authorization':'Bearer '+key})
    with urllib.request.urlopen(req,timeout=90) as r: return json.loads(r.read())

def check_image(url):
    req=urllib.request.Request(url,method='HEAD',headers={'User-Agent':'Mozilla/5.0'})
    with urllib.request.urlopen(req,timeout=30) as r:
        ct=r.headers.get('Content-Type','').split(';')[0].lower()
        if r.status != 200 or ct != 'image/png': raise RuntimeError(f'asset failed: {url} {r.status} {ct}')

assets='https://raw.githubusercontent.com/kimyeongsu550504-hub/forest-carousel-assets/master/2026-12-29'
for slug in content:
    assert all(len(t)<=300 for t in content[slug]['threads']), slug
    for i in range(1,6): check_image(f'{assets}/{slug}/{i:02d}.png')

account=call('{ account { id timezone organizations { id name } } }')
orgs=account['data']['account']['organizations']
org=orgs[0]
channels=call('query($input: ChannelsInput!){ channels(input:$input){ id name displayName service isDisconnected } }',{'input':{'organizationId':org['id']}})['data']['channels']
active=[c for c in channels if c['service'] in ('threads','instagram') and not c['isDisconnected']]
by_service={}
for c in active:
    by_service.setdefault(c['service'],[]).append(c)
# Resolve both services by profile name, not remembered IDs.
profile='kys0409'
by={}
for service in ('threads','instagram'):
    matches=[c for c in active if c['service']==service and c['displayName']==profile]
    if len(matches)!=1: raise RuntimeError(f'expected one active {service} channel for {profile}, got {len(matches)}')
    by[service]=matches[0]

times=['2026-12-29T23:10:00.000Z','2026-12-30T03:10:00.000Z','2026-12-30T11:30:00.000Z']
create='''mutation($input: CreatePostInput!){ createPost(input:$input){ ... on PostActionSuccess { post { id } } ... on InvalidInputError { message } ... on UnexpectedError { message } ... on UnauthorizedError { message } ... on RestProxyError { message } } }'''
read='''query($input: PostInput!){ post(input:$input){ id dueAt channelId channelService text assets { __typename } metadata { __typename ... on InstagramPostMetadata { type shouldShareToFeed isAiGenerated } } } }'''
results=[]
for slug,a in content.items():
    for i,text in enumerate(a['threads']):
        inp={'channelId':by['threads']['id'],'assets':[],'dueAt':times[i],'mode':'customScheduled','needsApproval':False,'schedulingType':'automatic','text':text,'source':a['link'],'aiAssisted':True,'metadata':{'threads':{'type':'post'}}}
        resp=call(create,{'input':inp}); post=((resp.get('data') or {}).get('createPost') or {}).get('post')
        results.append({'slug':slug,'kind':'threads','slot':i+1,'dueAt':times[i],'response':resp,'post':post,'channel':by['threads']})
    imgs=[{'image':{'url':f'{assets}/{slug}/{i:02d}.png'}} for i in range(1,6)]
    inp={'channelId':by['instagram']['id'],'assets':imgs,'dueAt':times[2],'mode':'customScheduled','needsApproval':False,'schedulingType':'automatic','text':a['caption'],'source':a['link'],'aiAssisted':True,'metadata':{'instagram':{'type':'post','shouldShareToFeed':True,'isAiGenerated':True}}}
    resp=call(create,{'input':inp}); post=((resp.get('data') or {}).get('createPost') or {}).get('post')
    results.append({'slug':slug,'kind':'instagram','dueAt':times[2],'response':resp,'post':post,'channel':by['instagram']})

for r in results:
    if not r['post'] or not r['post'].get('id'):
        r['verified']=False
        continue
    rb=call(read,{'input':{'id':r['post']['id']}})
    data=(rb.get('data') or {}).get('post')
    r['readback']=data
    expected_assets=5 if r['kind']=='instagram' else 0
    r['verified']=bool(data and data.get('channelId')==r['channel']['id'] and data.get('channelService')==r['channel']['service'] and data.get('dueAt')==r['dueAt'] and len(data.get('assets') or [])==expected_assets)

out={'organization':org,'channels':by,'results':results,'verifiedCount':sum(x.get('verified',False) for x in results)}
(ROOT/'buffer_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
summary={'channels':by,'verifiedCount':out['verifiedCount'],'total':len(results),'results':[{'slug':r['slug'],'kind':r['kind'],'slot':r.get('slot'),'postId':(r.get('post') or {}).get('id'),'verified':r.get('verified'),'readback':r.get('readback'),'errors':r.get('response',{}).get('errors'),'message':((r.get('response',{}).get('data') or {}).get('createPost') or {}).get('message')} for r in results]}
print(json.dumps(summary,ensure_ascii=False,indent=2))
if out['verifiedCount'] != len(results): raise SystemExit(2)
