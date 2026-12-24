"""Builds baseline-6mo.json and summary figures from rows.py. Run: python3 build_baseline.py"""
import json, os, collections
HERE=os.path.dirname(os.path.abspath(__file__))
ns={}; exec(open(os.path.join(HERE,'rows.py')).read(), ns); R=ns['R']
def S(t): return {"label":t[0],"url":t[1],"tier":t[2],"kind":t[3]}
out=[]
for k in sorted(R,key=lambda r:(r['rep'],r['id'])):
    assert "2026-06-04"<=k['rep']<="2026-12-03", k['id']
    src=[S(s) for s in k['src']]
    for s in src: assert s['url'].startswith('https://'), k['id']
    row={"id":k['id'],"org":k['org'],"sector":k['sector'],"country":"Australia",
         "incident_date":k['inc'],"date_reported":k['rep'],"method":k['method'],"impact":k['impact'],
         "method_tier":k['tier']}
    if k.get('ai'):
        m,c,note,idx=k['ai']; row["ai"]={"mentioned":m or c,"confirmed":c,"note":note,"sources":[src[i] for i in idx]}
        if k.get('ai_label'): row["ai"]["label"]=k['ai_label']
    else:
        row["ai"]={"mentioned":False,"confirmed":False,"note":"","sources":[]}
    row["human"]=[{"type":t,"status":st,"note":n,"source":src[i]} for (t,st,n,i) in k.get('human',[])]
    row["sources"]=src; row["caveats"]=k.get('cav',[]); row["checked"]=k.get("checked","2026-12-14"); row["demo"]=True
    row["wave"]="au-baseline-jun-dec-2026"
    c,st,b,la,lo=k['loc']
    row.update(location_city=c,location_state=st,location_basis=b,location_lat=la,location_lon=lo,
               location_note="Approximate; head office cities were not individually checked for the baseline.")
    out.append(row)
json.dump(out,open(os.path.join(HERE,'baseline-6mo.json'),'w'),indent=1,ensure_ascii=False)
def ai(r): return "confirmed" if r['ai']['confirmed'] else "mentioned" if r['ai']['mentioned'] else "none"
def hf(r): h=r['human']; return "confirmed" if any(x['status']=="confirmed" for x in h) else "mentioned" if h else "none"
def figs(rows):
    n=len(rows); return dict(n=n,ai_mentioned=sum(ai(r)!="none" for r in rows),ai_confirmed=sum(ai(r)=="confirmed" for r in rows),
        hacs_mentioned=sum(hf(r)!="none" for r in rows),hacs_confirmed=sum(hf(r)=="confirmed" for r in rows))
summ={"window":"Australian incidents first reported 4 Jun to 3 Dec 2026","total":figs(out),"by_month":{}}
by=collections.defaultdict(list)
for r in out: by[r['date_reported'][:7]].append(r)
for m in sorted(by): summ["by_month"][m]=figs(by[m])
summ["ai_rows"]=[(r['org'],ai(r)) for r in out if ai(r)!="none"]
summ["hacs_rows"]=[(r['org'],hf(r)) for r in out if hf(r)!="none"]
json.dump(summ,open(os.path.join(HERE,'baseline-summary.json'),'w'),indent=1,ensure_ascii=False)
print(json.dumps(summ,indent=1,ensure_ascii=False))
