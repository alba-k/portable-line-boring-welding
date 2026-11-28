import win32com.client, json, sys
sw = win32com.client.GetActiveObject("SldWorks.Application")
d = sw.GetFirstDocument; doc=None
while d:
    print(d.GetTitle)
    if d.GetTitle.startswith("211203-30-1004-R00"): doc=d
    d=d.GetNext
res=[]
for c in doc.GetComponents(False):
    t=c.Transform2.ArrayData
    res.append(dict(name=c.Name2, part=c.GetPathName.split("\\")[-1], sup=bool(c.IsSuppressed), R=list(t[:9]), T=[x*1000 for x in t[9:12]]))
json.dump(res, open(sys.argv[1],"w"), indent=1)
print(len(res))
for r in res:
    if r["part"].startswith(("211203-15-1015","211203-15-1014","MotorPaso","211203-15-1022","211203-15-1016","Acople--MJC25--Arana")): print(r["name"][-50:], [round(x,2) for x in r["T"]], [round(x,3) for x in r["R"]])
