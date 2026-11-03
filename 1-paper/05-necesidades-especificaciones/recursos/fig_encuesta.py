import csv,sys,collections
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
for f in ['/usr/share/texmf/fonts/opentype/public/lm/lmroman10-regular.otf','/usr/share/texmf/fonts/opentype/public/lm/lmroman10-bold.otf']: fm.fontManager.addfont(f)
plt.rcParams.update({'font.family':'Latin Modern Roman','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.titlesize':10.5,'axes.titleweight':'bold'})
csvp,out=sys.argv[1],sys.argv[2]
r=list(csv.reader(open(csvp,encoding='utf-8-sig'))); rows=r[1:]
OP=[x for x in rows if x[2].startswith('Operador') and x[11].strip()]
TE=[x for x in rows if x[2].startswith('Técnico')]
IN,OUT='#1f3a64','#b9c2d0'
def panel(ax,data,col,cats,labels,ok,title,n,xl):
    c=collections.Counter(x[col] for x in data)
    v=[sum(c[k] for k in c if k.startswith(cat)) for cat in cats]
    b=ax.bar(range(len(v)),v,color=[IN if i in ok else OUT for i in range(len(v))],width=0.65)
    for i,val in enumerate(v):
        if val: ax.text(i,val+0.08,f'{val}/{n}',ha='center',va='bottom',fontsize=9)
    ax.set_xticks(range(len(v))); ax.set_xticklabels(labels,fontsize=8.5)
    ax.set_title(title); ax.set_xlabel(xl,fontsize=9); ax.set_ylim(0,max(v)+1.2); ax.set_yticks(range(0,max(v)+2))
    ax.tick_params(axis='y',labelsize=8.5)
# Operadores
n=len(OP); fig,axs=plt.subplots(1,3,figsize=(9,2.7))
panel(axs[0],OP,11,['1 a 3','4 a 8','9 a 15','Más de 15'],['1–3','4–8','9–15','>15'],[0,1],'(a) Salidas de servicio',n,'veces por mes')
panel(axs[1],OP,12,['Menos de 1','1 a 2','3 a 4','Más de 4'],['<1','1–2','3–4','>4'],[1,2,3],'(b) Tiempo fuera de servicio',n,'días por evento')
panel(axs[2],OP,13,['Portátil','Ambas','Estacionario'],['Portátil','Ambas','Estacionario'],[0,1],'(c) Modalidad preferida',n,'')
axs[0].set_ylabel('Operadores')
fig.tight_layout(); fig.savefig(out+'/encuesta-operadores.png',dpi=300); plt.close(fig)
# Técnicos
n=len(TE); fig,axs=plt.subplots(1,4,figsize=(11,2.8))
panel(axs[0],TE,3,['Menos de 30','30 mm a 60','61 mm','101 mm','Más de 150'],['<30','30–60','61–100','101–150','>150'],[1,2,3],'(a) Diámetro interior',n,'mm')
panel(axs[1],TE,4,['Hasta 100','101 mm','201 mm','401 mm','Más de 600'],['0–100','101–200','201–400','401–600','>600'],[0,1,2,3],'(b) Longitud entre ojos',n,'mm')
panel(axs[2],TE,5,['Hasta 10','10.1','20.1','40.1','Más de 60'],['0–10','10–20','20–40','40–60','>60'],[0,1,2,3],'(c) Rellenado continuo',n,'mm')
panel(axs[3],TE,10,['Monofásico','Generador','Trifásico'],['220 V','Generador','380 V'],[0,1,2],'(d) Suministro eléctrico',n,'')
axs[0].set_ylabel('Técnicos')
fig.tight_layout(); fig.savefig(out+'/encuesta-tecnicos.png',dpi=300); plt.close(fig)
print('ok',len(OP),len(TE))
