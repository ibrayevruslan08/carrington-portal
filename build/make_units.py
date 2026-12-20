# Builds units.json from src/*.tsv — the units transcribed from Carrington Group price lists (image PDFs on the developer's Drive).
# Columns: block no type floor closed terrace roof total price status (smg.tsv has garage/storage after closed).
import json,os,csv
here=os.path.dirname(os.path.abspath(__file__)); src=os.path.join(here,'..','src')
P={ # file, project id, price-list date, type map {code:(type id, rooms)}
 'ap':('atlantis-pearl','2026-11-18',{('1','Garden'):('1g','1+1'),('1','Penthouse'):('1p','1+1'),('2','Penthouse'):('2p','2+1')}),
 'lg':('lagoon','2026-04-27',{'3D':('3d','3+1'),'2RD':('2rd','2+1')}),
 'smg':('smg','2026-11-10',{'1':('1','1+1'),'1L':('1l','1+1'),'2L':('2l','2+1')}),
 'm5':('malibu5','2026-06-19',{'S':('s','Студия'),'1':('1','1+1'),'1L':('1l','1+1'),'2L':('2l','2+1'),'APT':('apt','Апартаменты'),'SHOP':('shop','Магазин')}),
 'm6':('malibu6','2026-06-19',{'S':('s','Студия'),'1':('1','1+1'),'1D':('1d','1+1'),'2D':('2d','2+1')}),
 'dl':('deluxe','2026-07-15',{'4':('4','4+1'),'2':('2','2+1'),'4V':('v','4+1')}),
 'ph':('pinehill','2025-04-28',{'2':('2','2+1'),'3L':('3l','3+1'),'3V':('v','3+1'),'2V':('v','2+1')}),
 'pa':('parkavenue','2026-03-06',{'OFF2':('off2','Офис'),'OFF3':('off3','Офис'),'APT2':('apt2','2+1'),'APT3':('apt3','3+1')}),
}
FL={'Garden':'1 этаж, сад','Penthouse':'Пентхаус','Duplex':'Дуплекс','Villa':'Вилла','Ground':'1 этаж'}
def floor(f): return FL.get(f) or (f.replace('Floor ','')+' этаж' if f.startswith('Floor') else f)
num=lambda s: float(s) if '.' in s else int(s)
out={}
for pid,(fn,upd,tm) in P.items():
    us=[]
    for r in csv.reader(open(os.path.join(src,fn+'.tsv')),delimiter='\t'):
        if not r or r[0].startswith('#'): continue
        gar=None; pool=None
        if len(r)==11 and r[-1].startswith('pool'): pool=r.pop().split()[1]
        if pid=='smg': blk,no,ty,fl,cl,gar,te,ro,tot,pr,st=r
        else: blk,no,ty,fl,cl,te,ro,tot,pr,st=r
        t,rooms=tm.get((ty,fl)) or tm[ty]
        uid=blk+'-'+no
        u={'id':uid,'label':uid,'blk':blk,'t':t,'rooms':rooms,'floor':floor(fl),'gross':num(tot),'net':num(cl)}
        if num(te): u['ter']=num(te)
        if num(ro): u['roof']=num(ro)
        if gar and num(gar): u['garage']=num(gar)
        if pool: u['pool']=num(pool)
        if num(pr): u['price']=num(pr)
        u['st']=st; u['upd']=upd
        us.append(u)
    out[pid]=us
json.dump(out,open(os.path.join(here,'units.json'),'w'),ensure_ascii=False,indent=0)
print({k:len(v) for k,v in out.items()}, sum(len(v) for v in out.values()))
