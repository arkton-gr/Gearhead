import csv,re,sys
from cars import CARS
def load(p): return list(csv.DictReader(open(p)))
def check(rows):
    bad=[]
    for k,(art,name,mk,rx,y,c,l,ps) in CARS.items():
        ok=near=None
        for x in rows:
            if not x['make'].lower().startswith(mk.lower().split()[0]): continue
            g=x['generation'];
            if not re.search(rx if rx[0]=='^' else re.escape(rx),g,re.I): continue
            if x['gen_year_start']!=str(y): continue
            near=(near or [])+[(g,x['cylinders'],x['displacement_cc'],x['power_hp'])]
            if x['cylinders']!=str(c): continue
            if l and abs(float(x['displacement_cc'] or 0)/1000-l)>.07: continue
            if ps and abs(float(x['power_hp'] or 0)-ps)>ps*.015+1: continue
            ok=1;break
        if not ok: bad.append((k,CARS[k][4:],(near or [])[:6]))
    return bad
if __name__=="__main__":
    b=check(load(sys.argv[1]));print(len(CARS),'μοντέλα,',len(b),'δεν επιβεβαιώθηκαν');[print(x) for x in b]
