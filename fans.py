import json,time,urllib.request
req=urllib.request.Request("https://api.bilibili.com/x/relation/stat?vmid=19295446",headers={"User-Agent":"Mozilla/5.0","Referer":"https://space.bilibili.com/19295446"})
r=json.load(urllib.request.urlopen(req,timeout=30))
if r["code"]!=0: raise SystemExit("B站返回错误: "+str(r))
n,now=r["data"]["follower"],int(time.time())
a=json.load(open("fans.json"))
if not a or a[-1][1]!=n or now-a[-1][0]>=86400:
    a.append([now,n]); json.dump(a,open("fans.json","w"))
