"""Validate CSV/JSON consistency and (optionally) that source/practice URLs resolve. Usage: python scripts/validate.py [--no-net]"""
import csv,glob,json,sys,urllib.request
ok=True
for c in glob.glob("data/*.csv"):
    rows=list(csv.DictReader(open(c,encoding="utf-8")))
    j=json.load(open(c.replace(".csv",".json"),encoding="utf-8"))
    key=[k for k in j if isinstance(j[k],list)][0]
    assert len(rows)==len(j[key]),f"{c}: row count mismatch"
    for r in rows:
        assert r["source_url"].startswith("https://"),r["id"]
        assert r["last_verified"],r["id"]
    print(c,len(rows),"rows")
    if "--no-net" not in sys.argv:
        for r in rows:
            for u in [r["source_url"],r["practice_url"]]:
                if not u: continue
                try:
                    req=urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}); code=urllib.request.urlopen(req,timeout=30).status
                except Exception as e: code=repr(e)[:60]
                print(" ",code,u)
