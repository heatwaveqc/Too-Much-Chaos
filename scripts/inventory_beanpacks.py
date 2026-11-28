#!/usr/bin/env python3
"""Read public release manifests and independent Modpack Index catalogs.
No mod JARs downloaded, no archive members executed or extracted to disk.
"""
import csv, hashlib, io, json, time, urllib.request, urllib.parse, zipfile
from pathlib import Path
from datetime import datetime, timezone

OUT = Path("docs/research/beanpacks")
PACKS = [
 ("refried",610895,4914734,"BeanPack Refried-104R.zip","1.18.2",44900),
 ("refrigerated",392519,5979931,"BeanPack Refrigerated-4.3R.zip","1.19.2",60398),
 ("regurgitated",646530,8245298,"Regurgitated-8.8R.zip","1.20.1",49423),
]
def get(url, limit):
    req=urllib.request.Request(url,headers={"User-Agent":"TMC-source-inventory/1.0 (public manifest research)","Accept":"*/*"})
    with urllib.request.urlopen(req,timeout=90) as resp:
        b=resp.read(limit+1)
    if len(b)>limit: raise ValueError("response too large")
    return b
def save(path,obj):
    path.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
def catalog(indexid):
    u=f"https://www.modpackindex.com/api/v1/modpack/{indexid}/mods"
    result=json.loads(get(u,80*1024*1024))
    data=result.get("data",[]) if isinstance(result,dict) else result
    if not isinstance(data,list) or not data: raise ValueError("no catalog rows")
    if isinstance(result,dict) and (result.get("links") or {}).get("next"):
        raise ValueError("catalog unexpectedly paginated")
    rows=[]
    for row in data:
        cid=(row.get("curse_info") or {}).get("curse_id") or row.get("curse_id")
        rows.append({"name":row.get("name"),"curse_project_id":cid,"index_id":row.get("id"),"url":(row.get("links") or {}).get("curseforge") or row.get("url"),"categories":[c.get("name") for c in row.get("categories",[]) if isinstance(c,dict)]})
    return rows
def release(fid, filename, mc):
    errors=[]
    for host in ["mediafilez.forgecdn.net","media.forgecdn.net"]:
        url=f"https://{host}/files/{fid//1000}/{fid%1000:03}/{urllib.parse.quote(filename)}"
        try:
            raw=get(url,220*1024*1024)
            with zipfile.ZipFile(io.BytesIO(raw)) as z:
                info=z.getinfo("manifest.json")
                if info.file_size>8*1024*1024: raise ValueError("manifest oversized")
                m=json.loads(z.read(info))
                override_jars=sorted(n for n in z.namelist() if n.lower().endswith(".jar"))
            if m["minecraft"]["version"]!=mc or not m["files"]: raise ValueError("manifest mismatch")
            ids=[(int(x["projectID"]),int(x["fileID"])) for x in m["files"]]
            if len(ids)!=len(set(ids)): raise ValueError("duplicate project/file pairs")
            return m,override_jars,hashlib.sha256(raw).hexdigest(),url
        except Exception as e: errors.append(f"{host}: {e}")
    raise ValueError("; ".join(errors))
def main():
    OUT.mkdir(parents=True,exist_ok=True)
    summaries=[]; union={}
    for slug,pid,fid,filename,mc,indexid in PACKS:
        s={"pack":slug,"project_id":pid,"file_id":fid,"minecraft":mc,"catalog_index_id":indexid,"observed_utc":datetime.now(timezone.utc).isoformat()}
        rows=[]
        try:
            rows=catalog(indexid)
            save(OUT/f"{slug}-catalog.json",rows)
            s["catalog_count"]=len(rows)
        except Exception as e: s["catalog_error"]=str(e)
        names={str(x["curse_project_id"]):x["name"] for x in rows if x["curse_project_id"]}
        try:
            m,jars,digest,url=release(fid,filename,mc)
            # Store factual manifest identifiers and loader metadata, not archive contents.
            s.update({"archive_sha256":digest,"archive_url":url,"manifest_name":m.get("name"),"manifest_version":m.get("version"),"loaders":m["minecraft"].get("modLoaders"),"manifest_count":len(m["files"]),"override_jar_paths":jars})
            with (OUT/f"{slug}-manifest.csv").open("w",newline="",encoding="utf-8") as f:
                w=csv.writer(f);w.writerow(["curse_project_id","curse_file_id","required","catalog_name"])
                for x in sorted(m["files"],key=lambda x:(x["projectID"],x["fileID"])):
                    pid2=x["projectID"]; name=names.get(str(pid2),"")
                    w.writerow([pid2,x["fileID"],x.get("required"),name])
                    item=union.setdefault(pid2,{"name":name,"packs":{}})
                    if not item["name"]: item["name"]=name
                    item["packs"].setdefault(slug,[]).append(x["fileID"])
            s["named_manifest_count"]=sum(str(x["projectID"]) in names for x in m["files"])
        except Exception as e: s["manifest_error"]=str(e)
        summaries.append(s);print(json.dumps(s),flush=True)
    save(OUT/"collection-results.json",summaries)
    with (OUT/"manifest-union.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f);w.writerow(["curse_project_id","catalog_name"]+[p[0] for p in PACKS])
        for pid,item in sorted(union.items()):
            w.writerow([pid,item["name"]]+[";".join(map(str,item["packs"].get(p[0],[]))) for p in PACKS])
    print("Unique manifest projects:",len(union))
if __name__=="__main__": main()
