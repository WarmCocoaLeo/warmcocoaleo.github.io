import json,re
from deep_translator import GoogleTranslator
p=re.split(r"^\[(\w+)\]$",open("content.txt",encoding="utf-8-sig").read().replace("\r",""),flags=re.M)
src={p[i]:p[i+1].strip("\n") for i in range(1,len(p),2)}
data=json.load(open("translations.json",encoding="utf-8"))
for lang in ("ja","en","ko"):
    t=GoogleTranslator(source="zh-CN",target=lang)
    for k,v in src.items():
        if data["_src"].get(k)!=v or k not in data[lang]:
            data[lang][k]="\n".join(t.translate(x) or x if x.strip() else x for x in v.split("\n"))
data["_src"]=src
json.dump(data,open("translations.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
