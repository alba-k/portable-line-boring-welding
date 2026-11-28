import win32com.client, json
sw = win32com.client.GetActiveObject("SldWorks.Application")
d = sw.GetFirstDocument; doc=None
while d:
    if d.GetTitle == "211203-30-1004-R01--SubEnsambleUnionAvance.SLDASM": doc=d
    d=d.GetNext
res=[]
for c in doc.GetComponents(False):
    t=c.Transform2.ArrayData
    res.append(dict(name=c.Name2, part=c.GetPathName.split("\\")[-1], sup=bool(c.IsSuppressed), R=list(t[:9]), T=[x*1000 for x in t[9:12]]))
json.dump(res, open(r"C:\Users\mauri\AppData\Local\Temp\claude\bb9b8f8e1ba235ef\0878cf86-a8f5-4bab-a678-dce1bb82aa37\scratchpad\r01.json","w"), indent=1)
print(len(res))
