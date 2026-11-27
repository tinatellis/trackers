import json,csv,sys
src,out=sys.argv[1],sys.argv[2]
d=json.load(open(src))
topics=[t["key"] for t in d["meta"]["topics"]]
st=d["meta"]["statuses"]
with open(out,"w",newline="") as f:
    w=csv.writer(f)
    w.writerow(["code","jurisdiction","law","topic","status","in_force_since","details","official_source","reviewed"])
    for j in d["jurisdictions"]:
        for k in topics:
            c=j.get("topics",{}).get(k) or {"s":"no","t":"No provision found in this jurisdiction's employment standards or human rights legislation.","src":j.get("none","")}
            w.writerow([j["code"],j["name"],j["law"],k,st[c["s"]],c.get("since",""),c["t"],c["src"],d["meta"]["reviewed"]])
print("rows written")
