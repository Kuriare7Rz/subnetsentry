#!/usr/bin/env python3
"""SubnetSentry: score Bittensor subnet operational health from live public data.
Data: api.metagraph.sh (read-only registry). No keys, no chain writes."""
import json, sys, urllib.request, datetime
API="https://api.metagraph.sh/api/v1/subnets"
def fetch(url=API):
    req=urllib.request.Request(url,headers={"User-Agent":"SubnetSentry/0.1"})
    with urllib.request.urlopen(req,timeout=30) as r: return json.load(r)["data"]["subnets"]
def score(s, now=None):
    now=now or datetime.datetime.now(datetime.timezone.utc)
    pts,flags=0,[]
    if s.get("lifecycle")=="active": pts+=25
    else: flags.append(f"lifecycle={s.get('lifecycle')}")
    pts+=min(20,(s.get("integration_readiness") or 0)/5)
    if (s.get("integration_readiness") or 0)<50: flags.append("low integration readiness")
    pts+=min(15,(s.get("official_surface_count") or 0)*5)
    if not s.get("official_surface_count"): flags.append("no official API surface")
    for f,label in [("docs_url","no docs"),("source_repo","no source repo"),("website_url","no website"),("contact_present","no contact")]:
        if s.get(f): pts+=5
        else: flags.append(label)
    gaps=s.get("gap_count") or 0; pts+=max(0,10-gaps*2)
    if gaps>=4: flags.append(f"{gaps} registry gaps")
    push=s.get("github_last_push_at")
    if push:
        age=(now-datetime.datetime.fromisoformat(push.replace("Z","+00:00"))).days
        pts+=10 if age<=30 else 5 if age<=90 else 0
        if age>90: flags.append(f"repo quiet {age}d")
    else: flags.append("no repo push data")
    if s.get("github_unreachable"): flags.append("repo unreachable"); pts-=10
    return max(0,min(100,round(pts))),flags
def report(subnets):
    rows=[]
    for s in subnets:
        sc,fl=score(s); rows.append({"netuid":s.get("netuid"),"name":s.get("name"),"score":sc,"flags":fl,
          "lifecycle":s.get("lifecycle"),"readiness":s.get("integration_readiness"),"surfaces":s.get("official_surface_count")})
    return sorted(rows,key=lambda r:r["score"])
if __name__=="__main__":
    rows=report(fetch())
    if "--json" in sys.argv: print(json.dumps(rows,indent=1))
    else:
        print(f"{len(rows)} subnets scored. Weakest first:\n")
        for r in rows[:25]: print(f"SN{r['netuid']:<4} {r['score']:>3}  {str(r['name'])[:28]:<28} {'; '.join(r['flags'][:3])}")
        print("\nStrongest:")
        for r in rows[-10:][::-1]: print(f"SN{r['netuid']:<4} {r['score']:>3}  {r['name']}")
