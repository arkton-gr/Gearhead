import json,random,re,sys
from cars import CARS
random.seed(7)
F1=json.load(open(sys.argv[1]));OUT=[]   # (cat, d, q, a, w1,w2,w3, expl, pic, src)
def add(cat,d,q,a,w,e,pic=None,src="data"):
    a=str(a);w=[str(x) for x in w];assert len(w)==3 and len({a,*w})==4,(q,a,w);OUT.append((cat,d,q,a,*w,e,pic,src))
N=lambda k:CARS[k][1]
gr=lambda x:str(x).replace('.',',')
def liters(k): return f"{gr(CARS[k][6])} λίτρα" if CARS[k][6] else ""
def spec(k):
    c,l,ps=CARS[k][5:];p=[x for x in(liters(k),f"{ps} PS" if ps else "") if x];return " και ".join(p)
# --- 1. κύλινδροι
NEAR={2:(3,4,1),3:(4,2,6),4:(6,3,5),5:(6,4,8),6:(8,4,12),8:(6,12,10),10:(8,12,6),12:(10,8,16),16:(12,8,10)}
CYL={1:"m5e39 458 aygo mx5 nsx chiron zonda phantom 812 350z urus elise contgt gt86".split(),
2:"i8 m2 m5f10 testa f50 550 944 928 718 murci gall temer countach nsx beat 300zx 3000gt rs2 ttrs xl1 up 4c 8c giulia db9 720s artura mc20 fordgt fordgt2 focrs3 fiestast fcoupe twinair 850 smartr dmc huayra lcs cat160 sls clkgtr 296 grcor".split(),
3:"m1 z8 308 dino 968 jalpa espada mx3 svx s8d3 rs6c5 phaeton lupo3l montreal thema kappa bora merak qp cygnet db7 one1 gemera eb110 tourb focrs1 avantime c30 copen sm 406c evora calibra viper".split()}
NOTE={"mx3":"Ένας από τους μικρότερους V6 που μπήκαν ποτέ σε παραγωγή.","thema":"Ο V8 της Ferrari σε ένα οικογενειακό σεντάν.","sm":"Ο V6 της Maserati σε Citroën.","cygnet":"Βασισμένο στο Toyota iQ.","passw8":"W8 αντί για V8, για να χωρά.","temer":"Ο V8 biturbo που πήρε τη θέση του V10 της Huracán.","xl1":"Δικύλινδρος diesel μαζί με ηλεκτροκινητήρα.","montreal":"V8 με καταγωγή από το αγωνιστικό 33.","m1":"Ο εξακύλινδρος στο κέντρο.","4c":"Τετρακύλινδρος turbo και βάρος κάτω από έναν τόνο."}
have=set("viper".split());seen=set()
for d,ks in CYL.items():
    for k in ks:
        if k in seen or k in have: continue
        seen.add(k);c=CARS[k][5]
        add("eng",d,f"Πόσους κυλίνδρους έχει {CARS[k][0]} {N(k)};",c,NEAR[c],(NOTE.get(k,"")+" "+(spec(k)+"." if spec(k) else "")).strip() or f"{c} κύλινδροι.")
# --- 2. σχέδια
PIC={"I3":("i8","smartr"),"I4":("4c","s2000"),"I5":("fcoupe","850","rs2"),"I6":("m3e36","m1"),"V6":("giulia","nsx","350z"),"V8":("458","urus","r8v8"),"V10":("m5e60","gall","s8d3"),"V12":("zonda","murci","miura","550"),"B6":("959","svx"),"B4":("gt86",),"W16":("chiron",),"R":()}
LAY={"I":"σε σειρά","V":"V","B":"boxer","W":"W"}
OKD={"I3":["458","giulia","mx5"],"I4":["i8","850","350z"],"I5":["mx5","m1","giulia"],"I6":["giulia","959","458"],"V6":["m3e36","458","959"],"V8":["m5e60","550","giulia"],"V10":["458","zonda","m3e46"],"V12":["gall","458","m5e60"],"B6":["350z","m3e46","718"],"B4":["mx5","s2000","4c"],"W16":["zonda","viper","miura"]}
for p,ks in PIC.items():
    for i,k in enumerate(ks):
        n=int(p[1:]);w=[x for x in OKD[p] if x!=k][:3]
        add("pic",2 if i==0 else 3,"Ποιο αυτοκίνητο έχει τέτοιο κινητήρα;",N(k),[N(x) for x in w],{"I":f"{n} κύλινδροι σε σειρά.","V":f"V{n}.","B":f"Boxer {n} κυλίνδρων.","W":"W16, ίδια διάταξη με τη Veyron."}[p[0]]+(" "+spec(k)+"." if spec(k) else ""),p)
# --- 3. ισχύς
PW=[(1,"458"),(1,"chiron"),(2,"f355"),(2,"360"),(2,"f50"),(2,"599"),(2,"m5e39"),(2,"m5f10"),(2,"giulia"),(2,"diablo"),(2,"murci"),(2,"gt86"),(2,"focrs3"),(2,"4c"),(2,"fk8"),(2,"720s"),(2,"rs2"),(2,"2cv"),(2,"f40"),(3,"959"),(3,"8c"),(3,"testa"),(3,"fcoupe"),(3,"thema"),(3,"mc20"),(3,"one77"),(3,"one1"),(3,"slr"),(3,"rs6c5"),(3,"xj220"),(3,"beat"),(3,"930"),(3,"focrs1"),(3,"q7")]
def around(v):
    st=100 if v>=1000 else 10 if v>=150 else 5 if v>50 else 5
    f=random.choice([(.8,.9,1.12),(.88,1.1,1.22),(.78,1.13,1.27),(.85,.93,1.15)]);w=[]
    for x in f:
        y=round(v*x/st)*st
        while y in w or abs(y-v)<v*.05: y+=st if x>1 else -st
        w.append(y)
    return w
g3=lambda v:f"{v:,}".replace(",",".") if v>=1000 else str(v)
for d,k in PW:
    v=CARS[k][7];add("num",d,f"Πόσα PS έχει {CARS[k][0]} {N(k)};",g3(v),[g3(x) for x in around(v)],f"{CARS[k][5]} κύλινδροι"+(f", {liters(k)}." if liters(k) else "."))
# --- 4. συγκρίσεις
CMP=[("ps",1,"s2000 x"),]
PS=[(1,"458 gt86 mx3 focrs1"),(1,"veyron enzo cgt 599"),(2,"f40 testa f355 308"),(2,"enzo f50 cgt murci"),(2,"giulia 8c qp m5e39"),(2,"m5e60 m3e92 m5e39 m3e46"),(2,"rs6c6 rs6c5 s8d3 r8v8"),(2,"xj220 f50 diablo 959"),(2,"one1 chiron 720s 812"),(2,"720s 488 huayra-x 458"),(3,"slr sls cgt-x lfa"),(3,"focrs3 focrs2 i30n 4c"),(3,"stinger 350z-x r35-x m2"),(3,"supra nsx rs2 300zx"),(3,"fcoupe rcz-x 156gta calibra"),(3,"clkgtr eb110 xj220 f50"),(3,"thema gt86 156gta quattro")]
def clean(s): return [x for x in s.split() if not x.endswith("-x")]
FIX={"720s 488 huayra-x 458":"720s 488 458 599","slr sls cgt-x lfa":"slr sls lfa f50","stinger 350z-x r35-x m2":"r35 stinger m2 m3e92","fcoupe rcz-x 156gta calibra":"fcoupe calibra gt86 ep3"}
def cmpq(cat,d,ks,q,idx,fmt,best=max):
    ks=ks.split();vals={k:CARS[k][idx] for k in ks};b=best(vals,key=vals.get);o=sorted(vals.values(),reverse=best is max)
    assert abs(o[0]-o[1])>=(o[0]*.03 if idx==7 else .1),(q,vals)
    add(cat,d,q,N(b),[N(k) for k in ks if k!=b],", ".join(f"{N(k)}: {fmt(v)}" for k,v in sorted(vals.items(),key=lambda t:-t[1] if best is max else t[1]))+".")
for d,ks in PS: cmpq("num",d,FIX.get(ks,ks),"Ποιο από αυτά έχει τα περισσότερα PS;",7,lambda v:g3(v))
for d,ks in [(1,"viper gt86 aygo mcf1"),(2,"m5e39 m3e92 458 f355"),(2,"slr lcs r8v8 458"),(2,"zonda clkgtr murci f12"),(3,"phantom 599 mcf1 contgt"),(3,"928 m1 thema 300zx")]: cmpq("eng",d,ks,"Ποιο από αυτά έχει τον μεγαλύτερο κινητήρα σε λίτρα;",6,lambda v:gr(v))
for d,a,w in [(2,"db9","720s fordgt lcs"),(2,"m5e60","m5e39 m5f10 m3e92"),(2,"850","focrs3 calibra elise"),(2,"r35","458 m5f10 db9"),(3,"kappa","thema montreal fulvia"),(3,"grcor","fk8 i30n focrs3"),(3,"s8d3","rs6c5 r8v8 m5e39"),(3,"avantime","focrs1 calibra speedster"),(3,"f12","458 488 roma")]:
    c=CARS[a][5];w=w.split();assert all(CARS[x][5]!=c for x in w),a
    add("eng",d,f"Ποιο από αυτά έχει {c} κυλίνδρους;",N(a),[N(x) for x in w],", ".join(f"{N(x)}: {CARS[x][5]}" for x in w)+".")
# --- 5. μάρκα από μοντέλο
import csv
rows=list(csv.DictReader(open(sys.argv[2])));ALL={}
for x in rows: ALL.setdefault((x['model']+' '+x['generation']).lower(),set()).add(x['make'])
def brand(d,m,mk,w,e):
    hit=[ms for t,ms in ALL.items() if re.search(r'\b'+re.escape(m.lower()),t)]
    assert any(mk.lower()[:5] in z.lower() for s in hit for z in s),(m,mk,hit[:3])
    assert not any(q.lower() in z.lower() for s in hit for z in s for q in w),(m,w,hit[:5])
    add("model",d,f"Ποια εταιρεία έφτιαξε το {m};",mk,w,e)
for t in [(1,"Panda","Fiat",["Renault","Seat","Peugeot"],"Το πρώτο βγήκε το 1980."),(1,"Qashqai","Nissan",["Toyota","Hyundai","Kia"],"Από τα μοντέλα που έκαναν μόδα τα crossover."),(1,"Scirocco","Volkswagen",["Audi","Opel","Seat"],"Πήρε όνομα από τον σιρόκο."),(1,"Jimny","Suzuki",["Daihatsu","Subaru","Mitsubishi"],"Μικρό τετρακίνητο με πλαίσιο."),
(1,"Corvette","Chevrolet",["Ford","Dodge","Pontiac"],"Η πρώτη βγήκε το 1953, με αμάξωμα από fiberglass."),(2,"Multipla","Fiat",["Renault","Citroën","Seat"],"Έξι θέσεις σε δύο σειρές των τριών."),(2,"Calibra","Opel",["Ford","Renault","Mazda"],"Κουπέ με πολύ χαμηλό συντελεστή αντίστασης για την εποχή του."),(2,"Copen","Daihatsu",["Suzuki","Honda","Mazda"],"Μικρό ανοιχτό με μεταλλική οροφή."),
(2,"Barchetta","Fiat",["Alfa Romeo","Lancia","Lotus"],"Το όνομα σημαίνει «βαρκούλα»."),(2,"Fulvia","Lancia",["Fiat","Alfa Romeo","Autobianchi"],"Με μπροστινή κίνηση και V4 στενής γωνίας."),(2,"Prelude","Honda",["Mazda","Toyota","Nissan"],"Κουπέ με πέντε γενιές ως το 2000."),(2,"Montreal","Alfa Romeo",["Lancia","Maserati","Fiat"],"Πήρε το όνομα από την Expo 67."),
(2,"Avantime","Renault",["Citroën","Peugeot","Fiat"],"Κουπέ και μονόχωρο μαζί. Σταμάτησε το 2003."),(2,"Corrado","Volkswagen",["Opel","Audi","Seat"],"Ο αντικαταστάτης του Scirocco."),(2,"Quattroporte","Maserati",["Lancia","Alfa Romeo","Ferrari"],"Σημαίνει «τετράπορτο»."),(2,"Manta","Opel",["Ford","Audi","Volvo"],"Αντίπαλος του Ford Capri."),
(3,"Montecarlo","Lancia",["Alfa Romeo","Fiat","Maserati"],"Από αυτό προέκυψε το αγωνιστικό 037."),(3,"Espada","Lamborghini",["Ferrari","Maserati","Lancia"],"Τετραθέσιο με V12, από το 1968."),(3,"Bora","Maserati",["Lamborghini","Ferrari","De Tomaso"],"Πήρε όνομα από άνεμο της Αδριατικής."),(3,"Zenvo ST1" if False else "Emira","Lotus",["Caterham","Morgan","TVR"],"Το όνομα αρχίζει από E, όπως θέλει η παράδοση."),
(3,"SVX","Subaru",["Mazda","Mitsubishi","Isuzu"],"Κουπέ με boxer 6 και παράθυρα μέσα στα παράθυρα."),(3,"Regera","Koenigsegg",["Pagani","Rimac","Spyker"],"Υβριδικό, χωρίς συμβατικό κιβώτιο."),(3,"Utopia","Pagani",["Koenigsegg","Bugatti","Rimac"],"Ο διάδοχος της Huayra."),(3,"Safrane","Renault",["Peugeot","Citroën","Lancia"],"Η έκδοση Biturbo είχε V6 με 268 PS.")]: brand(*t)
# --- 6. Formula 1
D={x['id']:x for x in F1['drivers']};S={}
for s in F1['seasons']:
    a=[x['driverId'] for x in s['driverStandings'] or [] if x['positionNumber']==1]
    if a:S[s['year']]=(a[0],{c['constructorId'] for x in s['entrants'] for c in x['constructors'] for z in c['drivers'] if z['driverId']==a[0]})
def champ(d,y,i,w,e):
    assert S[y][0]==i,(y,S[y]);add("race",d,f"Ποιος πήρε τον τίτλο της Formula 1 το {y};",D[i]['name'],[D[x]['name'] for x in w],e)
for t in [(1,2021,"max-verstappen",["lewis-hamilton","sergio-perez","charles-leclerc"],"Κρίθηκε στον τελευταίο γύρο του Άμπου Ντάμπι."),(1,2025,"lando-norris",["max-verstappen","oscar-piastri","george-russell"],"Ο πρώτος του τίτλος, με McLaren."),(1,2026,"kimi-antonelli",["george-russell","max-verstappen","lando-norris"],"Με Mercedes."),(1,2005,"fernando-alonso",["michael-schumacher","kimi-raikkonen","juan-pablo-montoya"],"Με Renault. Τον ξαναπήρε το 2006."),
(2,2016,"nico-rosberg",["lewis-hamilton","sebastian-vettel","daniel-ricciardo"],"Λίγες μέρες μετά ανακοίνωσε ότι σταματά."),(2,2009,"jenson-button",["sebastian-vettel","lewis-hamilton","rubens-barrichello"],"Με την Brawn."),(2,1996,"damon-hill",["jacques-villeneuve","michael-schumacher","david-coulthard"],"Γιος του Graham Hill: πρώτος πατέρας και γιος πρωταθλητές."),(2,1997,"jacques-villeneuve",["michael-schumacher","heinz-harald-frentzen","mika-hakkinen"],"Με Williams."),
(2,1998,"mika-hakkinen",["michael-schumacher","david-coulthard","eddie-irvine"],"Με McLaren. Τον κράτησε και το 1999."),(2,1992,"nigel-mansell",["ayrton-senna","riccardo-patrese","michael-schumacher"],"Με Williams."),(2,1976,"james-hunt",["niki-lauda","jody-scheckter","mario-andretti"],"Για έναν βαθμό από τον Lauda."),(3,1978,"mario-andretti",["ronnie-peterson","niki-lauda","carlos-reutemann"],"Με Lotus."),
(3,1982,"keke-rosberg",["didier-pironi","john-watson","alain-prost"],"Με μία μόνο νίκη όλη τη χρονιά."),(3,1979,"jody-scheckter",["gilles-villeneuve","alan-jones","jacques-laffite"],"Με Ferrari, που περίμενε μετά 21 χρόνια ως τον επόμενο."),(3,1980,"alan-jones",["nelson-piquet","carlos-reutemann","jacques-laffite"],"Ο πρώτος τίτλος οδηγού για τη Williams."),(3,1967,"denny-hulme",["jack-brabham","jim-clark","chris-amon"],"Ο μόνος Νεοζηλανδός πρωταθλητής."),
(3,1950,"nino-farina",["juan-manuel-fangio","luigi-fagioli","alberto-ascari"],"Ο πρώτος παγκόσμιος πρωταθλητής, με Alfa Romeo."),(3,1964,"john-surtees",["graham-hill","jim-clark","lorenzo-bandini"],"Ο μόνος πρωταθλητής και σε μοτοσικλέτες και στη Formula 1.")]: champ(*t)
assert D['keke-rosberg']['totalRaceWins']>0
def team(d,i,y,cid,a,w,e): assert S[y]==(i,{cid}),(S[y]);add("race",d,f"Με ποια ομάδα πήρε τον τίτλο ο {D[i]['name']} το {y};",a,w,e)
for t in [(1,"lewis-hamilton",2008,"mclaren","McLaren",["Mercedes","Red Bull","Ferrari"],"Ο πρώτος του. Στη Mercedes πήγε το 2013."),(2,"michael-schumacher",1994,"benetton","Benetton",["Ferrari","Williams","Jordan"],"Και το 1995. Στη Ferrari πήγε το 1996."),(2,"alain-prost",1993,"williams","Williams",["McLaren","Ferrari","Renault"],"Ο τέταρτος και τελευταίος του."),(2,"niki-lauda",1984,"mclaren","McLaren",["Ferrari","Brabham","Lotus"],"Για μισό βαθμό από τον Prost."),(3,"nelson-piquet",1983,"brabham","Brabham",["Williams","Lotus","Benetton"],"Με κινητήρα BMW turbo."),(3,"jackie-stewart",1969,"matra","Matra",["Tyrrell","Lotus","BRM"],"Τους άλλους δύο τους πήρε με Tyrrell."),(3,"emerson-fittipaldi",1974,"mclaren","McLaren",["Lotus","Brabham","Ferrari"],"Ο πρώτος, το 1972, ήταν με Lotus."),(3,"jim-clark",1965,"lotus","Lotus",["BRM","Cooper","Brabham"],"Την ίδια χρονιά κέρδισε και το Indy 500.")]: team(*t)
C={x['id']:x for x in F1['circuits']}
def track(d,i,a,w,e): add("race",d,f"Σε ποια χώρα είναι η πίστα {i[1]};",a,w,e);assert i[0] in C
for t in [(1,("suzuka","Suzuka"),"Ιαπωνία",["Κίνα","Νότια Κορέα","Μαλαισία"],"Η μόνη σε σχήμα οκταριού στη Formula 1."),(1,("spa-francorchamps","Spa-Francorchamps"),"Βέλγιο",["Γαλλία","Ολλανδία","Λουξεμβούργο"],"7 χιλιόμετρα, η μεγαλύτερη του σύγχρονου ημερολογίου."),(2,("interlagos","Interlagos"),"Βραζιλία",["Αργεντινή","Μεξικό","Πορτογαλία"],"Στο Σάο Πάολο."),(2,("zandvoort","Zandvoort"),"Ολλανδία",["Βέλγιο","Γερμανία","Δανία"],"Μέσα στις αμμοθίνες, δίπλα στη θάλασσα."),(3,("kyalami","Kyalami"),"Νότια Αφρική",["Κένυα","Αυστραλία","Μαρόκο"],"Τελευταίος αγώνας Formula 1 το 1993.")]: track(*t)
w=lambda i:D[i]['totalRaceWins']
add("race",2,"Πόσες νίκες στη Formula 1 έχει ο Ayrton Senna;",w('ayrton-senna'),[51,35,31],"Σε 161 αγώνες.") if D['ayrton-senna']['totalRaceStarts']==161 else print("senna starts",D['ayrton-senna']['totalRaceStarts'])
add("race",2,"Πόσες νίκες στη Formula 1 έχει ο Michael Schumacher;",w('michael-schumacher'),[81,101,72],"Το ρεκόρ του κράτησε ως το 2020, όταν τον πέρασε ο Hamilton.")
add("race",3,"Πόσες νίκες στη Formula 1 έχει ο Nigel Mansell;",w('nigel-mansell'),[21,25,41],"Μόνο ένας τίτλος, το 1992.")
assert D['stirling-moss']['totalChampionshipWins']==0;add("race",3,"Ποιος έχει τις περισσότερες νίκες στη Formula 1 χωρίς να πάρει ποτέ τίτλο;","Stirling Moss",["David Coulthard","Gerhard Berger","Ronnie Peterson"],f"{w('stirling-moss')} νίκες και τέσσερις συνεχόμενες φορές δεύτερος.")
best0=max((x for x in F1['drivers'] if not x['totalChampionshipWins']),key=lambda x:x['totalRaceWins']);assert best0['id']=='stirling-moss',best0['name']
exec(open('hand.py').read())
if __name__=="__main__":
    json.dump(OUT,open(sys.argv[3],'w'),ensure_ascii=False)
    import collections;print(len(OUT),collections.Counter(x[0] for x in OUT),collections.Counter(x[-1] for x in OUT))
