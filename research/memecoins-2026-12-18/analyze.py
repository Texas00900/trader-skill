"""Solana memecoin snapshot analysis (Jupiter Tokens API v2 dumps).

Usage: python3 analyze.py <data_dir>
<data_dir> holds jup_*.json files fetched from https://lite-api.jup.ag/tokens/v2
(toptrending|toptraded|toporganicscore/{1h,6h,24h}?limit=100 and /recent).
Writes rows.json next to <data_dir> and prints markdown tables to stdout.
"""
import json,glob,os,sys,statistics as st
from datetime import datetime,timezone
D=sys.argv[1]
NOW=datetime(2026,12,18,16,28,tzinfo=timezone.utc)
NONMEME={'stocks','rwa','stable','lst','original-lst','major','defi','commodities','equities','xstocks','prestocks','pre-ipo','yb','jup-lend-earn'}
allt={};src={}
for f in sorted(glob.glob(D+'/jup_*.json')):
    d=json.load(open(f))
    if not isinstance(d,list): continue
    k=os.path.basename(f)[4:-5]
    for x in d:
        allt[x['id']]=x; src.setdefault(x['id'],set()).add(k)
def ismeme(x):
    tg=set(x.get('tags') or [])
    if tg&NONMEME: return False
    if x.get('symbol') in('USDGO','RENDER','GRASS','sUSDai','ZEC','GEOD','ORE','NOS','BC','1WIN','FRONTIER','ARX','XFEE','ANTFUN','TRX','sUSD.infra','xORCA'): return False
    if x.get('symbol','').upper() in('SOL','USDC','USDT','WBTC','WETH','JUP','JLP','CBBTC'): return False
    return True
def age_d(x):
    c=(x.get('firstPool') or {}).get('createdAt') or x.get('createdAt')
    if not c: return None
    return (NOW-datetime.fromisoformat(c.replace('Z','+00:00'))).total_seconds()/86400
rows=[]
for x in allt.values():
    s24=x.get('stats24h') or {}; s1=x.get('stats1h') or {}; s6=x.get('stats6h') or {}
    v24=(s24.get('buyVolume') or 0)+(s24.get('sellVolume') or 0)
    ov=(s24.get('buyOrganicVolume') or 0)+(s24.get('sellOrganicVolume') or 0)
    a=x.get('audit') or {}
    rows.append(dict(id=x['id'],sym=x.get('symbol'),name=x.get('name'),meme=ismeme(x),lp=x.get('launchpad') or '-',
      mcap=x.get('mcap') or 0,liq=x.get('liquidity') or 0,hold=x.get('holderCount') or 0,v24=v24,org_share=(ov/v24*100 if v24 else 0),
      p1=s1.get('priceChange'),p6=s6.get('priceChange'),p24=s24.get('priceChange'),hc24=s24.get('holderChange'),
      traders=s24.get('numTraders') or 0,netb=s24.get('numNetBuyers') or 0,
      bs=( (s24.get('buyVolume') or 0)/(s24.get('sellVolume') or 1)),
      org=x.get('organicScore') or 0,orgl=x.get('organicScoreLabel'),ver=x.get('isVerified'),
      top10=a.get('topHoldersPercentage'),mintdis=a.get('mintAuthorityDisabled'),frzdis=a.get('freezeAuthorityDisabled'),
      devbal=a.get('devBalancePercentage'),devm=a.get('devMints'),age=age_d(x),
      mint=x.get('mintAuthority'),frz=x.get('freezeAuthority'),src=sorted(src[x['id']]),tags=x.get('tags') or []))
json.dump(rows,open(D+'/../rows.json','w'),indent=0,default=str)
M=[r for r in rows if r['meme']]
print('tokens total',len(rows),'meme',len(M))
def f(n):
    if n is None: return '-'
    for u,d in(('B',1e9),('M',1e6),('k',1e3)):
        if abs(n)>=d: return f'{n/d:.2f}{u}'
    return f'{n:.0f}'
def pc(v): return '-' if v is None else f'{v:+.1f}%'
def risk(r):
    flags=[]
    if r['mint']: flags.append('MINT')
    if r['frz']: flags.append('FREEZE')
    if r['top10'] and r['top10']>35: flags.append(f"TOP10 {r['top10']:.0f}%")
    if r['liq'] and r['mcap'] and r['liq']/r['mcap']<0.03: flags.append('LowLiq')
    if r['org']<30: flags.append('LowOrganic')
    if r['age'] is not None and r['age']<1: flags.append('<24h')
    if r['devbal'] and r['devbal']>5: flags.append(f"DEV {r['devbal']:.0f}%")
    return flags
for r in rows: r['flags']=risk(r)
json.dump(rows,open(D+'/../rows.json','w'),indent=0,default=str)
def table(L,title,n=25):
    print('\n##',title)
    print('| # | Token | Launchpad | MCap | Liq | Vol24h | 1h | 24h | Holders | Organic | Top10 | Wiek(d) | Flagi |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for i,r in enumerate(L[:n],1):
        t10='-' if r['top10'] is None else '%.0f%%'%r['top10']
        ag='-' if r['age'] is None else '%.1f'%r['age']
        fl=', '.join(r['flags']) or 'ok'
        print(f"| {i} | {r['sym']} | {r['lp']} | {f(r['mcap'])} | {f(r['liq'])} | {f(r['v24'])} | {pc(r['p1'])} | {pc(r['p24'])} | {f(r['hold'])} | {r['org']:.0f} | {t10} | {ag} | {fl} |")
table(sorted(M,key=lambda r:-r['mcap']),'Memy wg kapitalizacji',30)
table(sorted(M,key=lambda r:-r['v24']),'Memy wg wolumenu 24h',30)
table(sorted([r for r in M if r['p24'] is not None and r['liq']>20000],key=lambda r:-r['p24']),'Top wzrosty 24h (liq>20k)',15)
table(sorted([r for r in M if r['p24'] is not None and r['liq']>20000],key=lambda r:r['p24']),'Top spadki 24h (liq>20k)',15)
# aggregates
def agg(L,lab):
    tv=sum(r['v24'] for r in L); tm=sum(r['mcap'] for r in L)
    p=[r['p24'] for r in L if r['p24'] is not None]
    up=sum(1 for v in p if v>0)
    print(f"\n{lab}: n={len(L)} mcap={f(tm)} vol24={f(tv)} median24h={st.median(p):+.1f}% up={up}/{len(p)}")
agg(M,'MEME'); agg([r for r in rows if not r['meme']],'NON-MEME')
for b,(lo,hi) in {'>1B':(1e9,1e15),'100M-1B':(1e8,1e9),'10-100M':(1e7,1e8),'1-10M':(1e6,1e7),'<1M':(0,1e6)}.items():
    L=[r for r in M if lo<=r['mcap']<hi]
    if L: agg(L,'bucket '+b)
from collections import defaultdict
g=defaultdict(list)
for r in M: g[r['lp']].append(r)
for k,L in sorted(g.items(),key=lambda kv:-sum(r['v24'] for r in kv[1])): agg(L,'LP '+k)
ages=[r['age'] for r in M if r['age'] is not None]
print('\nage buckets', {k:sum(1 for a in ages if lo<=a<hi) for k,(lo,hi) in {'<1d':(-1,1),'1-7d':(1,7),'7-30d':(7,30),'30-180d':(30,180),'>180d':(180,1e9)}.items()})
print('flags count', {fl:sum(1 for r in M if any(x.startswith(fl) for x in r['flags'])) for fl in ['MINT','FREEZE','TOP10','LowLiq','LowOrganic','<24h','DEV']})
print('organic labels', {l:sum(1 for r in M if r['orgl']==l) for l in ['high','medium','low',None]})
v=sorted([r['v24'] for r in M],reverse=True); print('vol concentration top5 %.0f%% top10 %.0f%%'%(sum(v[:5])/sum(v)*100,sum(v[:10])/sum(v)*100))
