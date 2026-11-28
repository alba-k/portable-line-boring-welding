import win32com.client, os, pythoncom
from win32com.client import VARIANT
sw = win32com.client.GetActiveObject("SldWorks.Application")
out = r"C:\Users\mauri\AppData\Local\Temp\claude\bb9b8f8e1ba235ef\0878cf86-a8f5-4bab-a678-dce1bb82aa37\scratchpad\parts"
want = ["MotorPaso","211203-15-1014","211203-15-1015","211203-15-1016","211203-15-1017","Rodamiento--6000","Rodamiento--7201","Tuerca-KM1","Arandela-MB1","Acople--MJC25-10","Acople--MJC25-8","Acople--MJC25--Arana","Reten--10x22x7--Freudenberg--Goma","Reten--10x22x7--Freudenberg--Inserto","Chaveta-DIN6885","Pasador","Tornillo-ISO4762-M3"]
d = sw.GetFirstDocument
docs=[]
while d:
    docs.append(d); d=d.GetNext
for doc in docs:
    t = doc.GetTitle
    if doc.GetType != 1: continue
    for w in want:
        if t.startswith(w):
            name = t.split(".SLDPRT")[0]
            path = os.path.join(out, name + ".step")
            if os.path.exists(path): break
            e = VARIANT(pythoncom.VT_BYREF|pythoncom.VT_I4, 0)
            wr = VARIANT(pythoncom.VT_BYREF|pythoncom.VT_I4, 0)
            nul = VARIANT(pythoncom.VT_DISPATCH, None)
            ok = doc.Extension.SaveAs3(path, 0, 1|2, nul, nul, e, wr)
            print(name, ok, e.value, wr.value, os.path.exists(path))
            break
