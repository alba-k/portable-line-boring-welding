import cadquery as cq, json, numpy as np
SC=r"C:\Users\mauri\AppData\Local\Temp\claude\bb9b8f8e1ba235ef\0878cf86-a8f5-4bab-a678-dce1bb82aa37\scratchpad"
P=SC+r"\parts\\"
R01=json.load(open(SC+r"\r01.json"))
_cache={}
def load(n):
    if n not in _cache: _cache[n]=cq.importers.importStep(P+n+".step").val()
    return _cache[n]
def place(shape, R, T):
    M=np.array([[R[0],R[3],R[6]],[R[1],R[4],R[7]],[R[2],R[5],R[8]]])
    m=cq.Matrix([[M[0,0],M[0,1],M[0,2],T[0]],[M[1,0],M[1,1],M[1,2],T[1]],[M[2,0],M[2,1],M[2,2],T[2]]])
    return shape.transformGeometry(m) if False else shape.moved(cq.Location(cq.Plane(origin=tuple(T),xDir=tuple(M[:,0]),normal=tuple(M[:,2])))) 
def inner():
    out={}
    for c in R01:
        if c["sup"] or c["name"].count("/")==0 and c["part"].endswith(".SLDASM"): continue
        part=c["part"]
        if part.endswith(".SLDASM"): continue
        base=part[:-7]
        if base.startswith("Chaveta") and "-3" in c["name"].split("/")[-1][-3:]: continue
        if base.startswith("Pasador") or base.startswith("soporte"): continue
        if base.startswith("211203-15-1018"): continue
        if base.startswith("Reten"): base=base
        try: s=load(base)
        except Exception as e:
            print("skip",base,e); continue
        out[c["name"]]=place(s,c["R"],c["T"])
    return out
if __name__=="__main__":
    o=inner()
    for k,v in o.items():
        b=v.BoundingBox()
        print(k.split("/")[-1][:46].ljust(46),[round(x,2) for x in (b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax)])
