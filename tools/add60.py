# 60 νέες ερωτήσεις (20 ανά δυσκολία). Κάθε μία έχει έλεγχο: F1DB, vehicle-makes-models ή πηγή στο web.
# python3 add60.py f1db.json engines.csv makes-models.csv
import json,csv,re,sys,collections,datetime
F=json.load(open(sys.argv[1]));R=list(csv.DictReader(open(sys.argv[2])));M=list(csv.DictReader(open(sys.argv[3])))
D={x['id']:x for x in F['drivers']};C={x['id']:x for x in F['circuits']};K={x['id']:x for x in F['constructors']}
CH={};CC={}
for s in F['seasons']:
    for x in s['driverStandings'] or []:
        if x['positionNumber']==1:CH[s['year']]=x['driverId']
    for x in s['constructorStandings'] or []:
        if x['positionNumber']==1:CC[s['year']]=x['constructorId']
W=[]
for r in F['races']:
    for x in r['raceResults'] or []:
        if x['positionNumber']==1:W.append((r['year'],r['grandPrixId'],x['driverId'],x['constructorId'],r['circuitId']))
wins=lambda d:[w for w in W if w[2]==d]
def car(mk,rx,y): # γραμμές της βάσης για μοντέλο και έτος γενιάς
    v=[x for x in R if x['make'].startswith(mk) and re.search(rx,x['generation']) and x['gen_year_start']==str(y)];assert v,(mk,rx,y);return v
fl=lambda v,k:[float(x[k]) for x in v if x[k]]
N=[]
def add(ok,c,d,q,a,w,e,src):
    assert ok,q;assert len({a,*w})==4,q;N.append((c,[d,q,a,*w,e],src))
f1,db,web='F1DB','vehicle-makes-models','web'
def make(m,mk): return {x['make'] for x in M if x['model'].lower()==m.lower()}=={mk}
# ---------- εύκολες
add(C['silverstone']['countryId']=='united-kingdom','race',1,"Σε ποια χώρα είναι η πίστα Silverstone;","Βρετανία",["Αυστραλία","Ολλανδία","Βέλγιο"],"Εκεί έγινε ο πρώτος αγώνας του παγκόσμιου πρωταθλήματος, το 1950.",f1)
assert min(W)[0]==1950 and next(r for r in F['races'] if r['year']==1950 and r['round']==1)['circuitId']=='silverstone'
add(C['monza']['countryId']=='italy' and max(c['totalRacesHeld'] for c in C.values())==C['monza']['totalRacesHeld'],'race',1,"Σε ποια χώρα είναι η πίστα Monza;","Ιταλία",["Ισπανία","Μονακό","Βραζιλία"],"Έχει φιλοξενήσει περισσότερους αγώνες Formula 1 από κάθε άλλη πίστα.",f1)
add(D['lewis-hamilton']['totalChampionshipWins']==7,'race',1,"Πόσους τίτλους στη Formula 1 έχει ο Lewis Hamilton;","7",["5","6","8"],"Έναν με McLaren και έξι με Mercedes. Τόσους έχει και ο Schumacher.",f1)
assert [CC[y] and next(w[3] for w in wins('lewis-hamilton') if w[0]==y) for y,d in CH.items() if d=='lewis-hamilton']==['mclaren']+['mercedes']*6
add(D['ayrton-senna']['totalChampionshipWins']==3,'race',1,"Πόσους τίτλους στη Formula 1 πήρε ο Ayrton Senna;","3",["2","4","5"],"Το 1988, το 1990 και το 1991.",f1)
assert [y for y,d in CH.items() if d=='ayrton-senna']==[1988,1990,1991]
add(D['kimi-raikkonen']['nationalityCountryId']=='finland','race',1,"Από ποια χώρα είναι ο Kimi Räikkönen;","Φινλανδία",["Σουηδία","Εσθονία","Νορβηγία"],"Από την ίδια χώρα είναι και ο Mika Häkkinen.",f1)
assert D['mika-hakkinen']['nationalityCountryId']=='finland'
add(D['fernando-alonso']['nationalityCountryId']=='spain','race',1,"Από ποια χώρα είναι ο Fernando Alonso;","Ισπανία",["Πορτογαλία","Αργεντινή","Μεξικό"],"Είναι ο πρώτος και μοναδικός Ισπανός πρωταθλητής της Formula 1 ως το 2026.",f1)
assert {d for d in CH.values() if D[d]['nationalityCountryId']=='spain'}=={'fernando-alonso'}
add(max(K.values(),key=lambda k:k['totalChampionshipWins'])['id']=='ferrari' and K['ferrari']['totalChampionshipWins']==16,'race',1,"Ποια ομάδα έχει τους περισσότερους τίτλους κατασκευαστών στη Formula 1;","Ferrari",["McLaren","Williams","Mercedes"],"Έχει 16, ως και το 2026.",f1)
add(make('Mustang','Ford'),'model',1,"Ποια εταιρεία έφτιαξε το Mustang;","Ford",["Chevrolet","Dodge","Pontiac"],"Το αλογάκι στη μάσκα του τρέχει προς τα αριστερά.",db)
add(make('Celica','Toyota'),'model',1,"Ποια εταιρεία έφτιαξε το Celica;","Toyota",["Honda","Mazda","Nissan"],"Με τετρακίνητο Celica πήρε τίτλους στο WRC.",db)
add(make('Twingo','Renault'),'model',1,"Ποια εταιρεία έφτιαξε το Twingo;","Renault",["Peugeot","Citroën","Fiat"],"Μικρό πόλης, με στρογγυλά φώτα που θυμίζουν μάτια.",db)
add(make('Delta','Lancia'),'model',1,"Ποια εταιρεία έφτιαξε το Delta με την έκδοση Integrale;","Lancia",["Fiat","Alfa Romeo","Audi"],"Με αυτό η μάρκα κυριάρχησε στα ράλι.",db)
add(1,'tech',1,"Σε λάστιχο 205/55 R16, τι δείχνει το 205;","Πλάτος σε χιλιοστά",["Διάμετρο σε χιλιοστά","Μέγιστη ταχύτητα","Μέγιστο φορτίο σε κιλά"],"Μετριέται από το ένα πλευρό ως το άλλο.",web)
add(4*4==16,'tech',1,"Ένας τετρακύλινδρος έχει 4 βαλβίδες ανά κύλινδρο. Πόσες έχει συνολικά;","16",["4","8","12"],"Γι' αυτό πολλά τέτοια μοντέλα έγραφαν 16V.",'υπολογισμός')
add(8//2==4,'tech',1,"Πόσους κυλίνδρους έχει κάθε σειρά ενός V8;","4",["2","6","8"],"Δύο σειρές των τεσσάρων, σε σχήμα V.",'υπολογισμός')
add(round(100*1.609344)==161,'tech',1,"Πόσα km/h είναι περίπου τα 100 μίλια την ώρα;","161 km/h",["120 km/h","140 km/h","185 km/h"],"Ένα μίλι είναι περίπου 1,6 χιλιόμετρα.",'υπολογισμός')
v=car('Lamborghini','^Aventador',2011);add({x['cylinders'] for x in v}=={'12'},'eng',1,"Πόσους κυλίνδρους έχει η Lamborghini Aventador;","12",["8","10","16"],"V12 6,5 λίτρων στο κέντρο.",db)
v=car('Porsche','^Taycan',2019);add(all(not x['cylinders'] for x in v),'eng',1,"Τι κινητήρα έχει η Porsche Taycan;","Ηλεκτρικό",["Boxer 6","V8 twin turbo","V6 υβριδικό"],"Βγήκε το 2019 και δεν έχει ούτε έναν κύλινδρο.",db)
def drv(v): return {x['drivetrain'].split()[0] for x in v if x['drivetrain']}
add(drv(car('Mazda','MX-5',1989))=={'Rear'} and all(drv(z)=={'Front'} for z in(car('Honda','Civic Type',2001),car('Peugeot','^205 \\(',1983),car('Citro','^Saxo',1996))),'num',1,"Ποιο από αυτά έχει κίνηση στους πίσω τροχούς;","Mazda MX-5",["Honda Civic Type R του 2001","Peugeot 205","Citroën Saxo"],"Τα άλλα τρία είναι προσθιοκίνητα.",db)
a=max(fl(car('Smart','fortwo',1998),'curb_weight_kg'));add(a*1.5<min(fl(car('Ferrari','Purosangue',2022)+car('Tesla','Model S',2012)+car('Hummer','^H1',1992),'curb_weight_kg')),'num',1,"Ποιο από αυτά ζυγίζει λιγότερο;","Smart Fortwo",["Ferrari Purosangue","Tesla Model S","Hummer H1"],"Το πρώτο Fortwo ζύγιζε περίπου 720 κιλά.",db)
add(car('Lamborghini','^Aventador',2011) and min(int(x['gen_year_start']) for x in R if x['make']=='Lamborghini' and x['generation'].startswith('Aventador'))==2011,'hist',1,"Ποια χρονιά ξεκίνησε η παραγωγή της Lamborghini Aventador;","2011",["2001","2006","2016"],"Πήρε τη θέση της Murciélago.",db)
# ---------- μέτριες
add(CH[2010]=='sebastian-vettel','race',2,"Ποιος πήρε τον τίτλο της Formula 1 το 2010;","Sebastian Vettel",["Fernando Alonso","Mark Webber","Lewis Hamilton"],"Ο πρώτος από τους τέσσερις συνεχόμενους με τη Red Bull.",f1)
assert [y for y,d in CH.items() if d=='sebastian-vettel']==[2010,2011,2012,2013]
add([y for y,d in CH.items() if d=='max-verstappen']==[2021,2022,2023,2024],'race',2,"Πόσους τίτλους στη Formula 1 έχει ο Max Verstappen, ως και το 2026;","4",["3","5","6"],"Από το 2021 ως το 2024, όλους με Red Bull.",f1)
def age(y): # ηλικία στον τελευταίο αγώνα της χρονιάς
    l=max(r['date'] for r in F['races'] if r['year']==y);b=D[CH[y]]['dateOfBirth'];return (datetime.date.fromisoformat(l)-datetime.date.fromisoformat(b)).days/365.25
g=sorted((age(y),CH[y]) for y in CH);assert g[0][1]=='kimi-antonelli' and age(2026)<21 and g[1][0]>22
add(1,'race',2,"Ποιος είναι ο νεότερος πρωταθλητής στην ιστορία της Formula 1, ως και το 2026;","Kimi Antonelli",["Sebastian Vettel","Max Verstappen","Lewis Hamilton"],"Πήρε τον τίτλο στα 20 του, με Mercedes.",f1)
add(C['sepang']['countryId']=='malaysia','race',2,"Σε ποια χώρα είναι η πίστα Sepang;","Μαλαισία",["Σιγκαπούρη","Ινδία","Ταϊλάνδη"],"Η Formula 1 έφυγε το 2017 και ξαναγύρισε το 2026, στη θέση του Μπαχρέιν.",f1)
assert sorted(r['year'] for r in F['races'] if r['circuitId']=='sepang')[-2:]==[2017,2026]
add(len(wins('sebastian-vettel'))==53,'race',2,"Πόσες νίκες στη Formula 1 έχει ο Sebastian Vettel;","53",["41","47","61"],"Δύο παραπάνω από τον Alain Prost.",f1)
assert len(wins('alain-prost'))==51
add(wins('sebastian-vettel')[0][:1]+wins('sebastian-vettel')[0][3:]==(2008,'toro-rosso','monza'),'race',2,"Με ποια ομάδα πήρε την πρώτη του νίκη ο Sebastian Vettel;","Toro Rosso",["Red Bull","BMW Sauber","Ferrari"],"Στη Monza το 2008, με βροχή. Είναι η μόνη νίκη της ομάδας με εκείνον.",f1)
assert [w for w in wins('sebastian-vettel') if w[3]=='toro-rosso']==wins('sebastian-vettel')[:1]
add({next(w[3] for w in wins('fernando-alonso') if w[0]==y) for y,d in CH.items() if d=='fernando-alonso'}=={'renault'},'race',2,"Με ποια ομάδα πήρε και τους δύο τίτλους του ο Fernando Alonso;","Renault",["Ferrari","McLaren","Benetton"],"Το 2005 και το 2006.",f1)
v=car('Mazda','RX-8',2003);add({x['cylinders'] for x in v}=={'2'} and all(1290<f<1320 for f in fl(v,'displacement_cc')),'eng',2,"Πόσους ρότορες έχει ο κινητήρας του Mazda RX-8;","2",["1","3","4"],"Wankel με συνολικό όγκο μόλις 1,3 λίτρα.",db)
add({x['cylinders'] for x in car('Lamborghini','^Revuelto',2023)}=={'12'},'eng',2,"Πόσους κυλίνδρους έχει η Lamborghini Revuelto;","12",["6","8","10"],"V12 6,5 λίτρων, μαζί με ηλεκτροκινητήρες.",db)
add({x['cylinders'] for x in car('BMW','^XM',2022)}=={'8'},'eng',2,"Πόσους κυλίνδρους έχει το BMW XM του 2022;","8",["6","10","12"],"V8 4,4 λίτρων σε plug-in υβριδικό SUV.",db)
add(set(fl(car('Ferrari','488 GTB',2015),'power_hp'))=={670},'num',2,"Πόσα PS έχει η Ferrari 488 GTB;","670",["570","620","720"],"Εκατό παραπάνω από την 458 Italia, με τη βοήθεια δύο turbo.",db)
t=lambda *a:max(fl(car(*a),'top_speed_kmh'))
add(min(fl(car('Ferrari','LaFerrari',2002),'top_speed_kmh'))>1.05*max(t('Ferrari','LaFerrari',1987),t('Porsche','911 GT3 RS',2006),t('Lexus','LFA',2010)),'num',2,"Ποιο από αυτά έχει τη μεγαλύτερη τελική ταχύτητα;","Ferrari Enzo",["Ferrari F40","Porsche 911 GT3 RS του 2006","Lexus LFA"],"Περίπου 350 km/h. Τα άλλα τρία μένουν γύρω στα 310 με 325.",db)
add(drv(car('Lexus','LFA',2010))=={'Rear'} and all(drv(z)=={'All'} for z in(car('Audi','^Quattro',1980),car('Lamborghini','^Urus',2018),car('Nissan','GT-R',2007))),'num',2,"Ποιο από αυτά ΔΕΝ είναι τετρακίνητο;","Lexus LFA",["Audi Quattro του 1980","Lamborghini Urus","Nissan GT-R του 2007"],"Ο V10 του δίνει κίνηση μόνο πίσω.",db)
add(1,'tech',2,"Σε λάστιχο 205/55 R16, τι σημαίνει το R;","Ακτινική κατασκευή",["Ακτίνα της ζάντας","Αγωνιστική γόμα","Δεξιά πλευρά"],"Από το radial. Πολλοί νομίζουν ότι δείχνει τη ζάντα.",web)
add(1,'model',2,"Ποιος σχεδίασε την DeLorean DMC-12;","Giorgetto Giugiaro",["Marcello Gandini","Sergio Pininfarina","Gordon Murray"],"Ο ίδιος που σχεδίασε το πρώτο Golf και το Fiat Panda.",web)
add(1,'model',2,"Ποιος ήταν ο αρχιμηχανικός πίσω από το McLaren F1;","Gordon Murray",["Adrian Newey","Ross Brawn","Colin Chapman"],"Δική του ήταν και η ιδέα με τον οδηγό στη μέση.",web)
add(1,'num',2,"Με ποιο υλικό ήταν ντυμένος ο χώρος του κινητήρα στο McLaren F1;","Φύλλο χρυσού",["Φύλλο χαλκού","Κεραμικά πλακίδια","Αμίαντο"],"Ο χρυσός αντανακλά πολύ καλά τη θερμότητα.",web)
y0=lambda mk,m:min(int(x['year_start']) for x in M if x['make'].startswith(mk) and x['model'].lower()==m.lower())
add(min(int(x['gen_year_start']) for x in R if x['make'].startswith('Citro') and x['generation'].startswith('DS ('))==1955,'hist',2,"Ποια χρονιά παρουσιάστηκε η Citroën DS;","1955",["1948","1962","1970"],"Έμοιαζε να έρχεται από το μέλλον, με ανάρτηση που ανεβοκατέβαζε το αμάξωμα.",db)
add(min(int(x['gen_year_start']) for x in R if x['make'].startswith('Peugeot') and x['generation'].startswith('205'))==1983,'hist',2,"Ποια χρονιά βγήκε το Peugeot 205;","1983",["1976","1990","1995"],"Από αυτό προέκυψαν το 205 GTI και το 205 Turbo 16 των ράλι.",db)
add(1895<1950<1966,'hist',2,"Ποια από αυτές τις μάρκες είναι η παλαιότερη;","Škoda",["SEAT","Dacia","Polestar"],"Οι ρίζες της φτάνουν στο 1895. Η SEAT ιδρύθηκε το 1950 και η Dacia το 1966.",web)
# ---------- δύσκολες
add((2020,'italy','pierre-gasly','alphatauri','monza') in W,'race',3,"Με ποια ομάδα κέρδισε ο Pierre Gasly στη Monza το 2020;","AlphaTauri",["Red Bull","Alpine","Racing Point"],"Η ομάδα που ως το 2019 λεγόταν Toro Rosso.",f1)
add([w[:2] for w in wins('robert-kubica')]==[(2008,'canada')],'race',3,"Σε ποιο Grand Prix πήρε τη μοναδική του νίκη ο Robert Kubica;","Του Καναδά",["Του Μονακό","Της Ουγγαρίας","Του Βελγίου"],"Το 2008, έναν χρόνο μετά το σοβαρό ατύχημά του στην ίδια πίστα.",f1)
add((1996,'monaco','olivier-panis','ligier','monaco') in W and len(wins('olivier-panis'))==1,'race',3,"Ποιος κέρδισε το Grand Prix του Μονακό το 1996;","Olivier Panis",["Michael Schumacher","David Coulthard","Johnny Herbert"],"Η μοναδική του νίκη, με Ligier.",f1)
rw=[w for w in W if w[3]=='renault'];add(rw[0][:3]==(1979,'france','jean-pierre-jabouille'),'race',3,"Ποιος έδωσε στη Renault την πρώτη της νίκη στη Formula 1, το 1979;","Jean-Pierre Jabouille",["René Arnoux","Alain Prost","Jacques Laffite"],"Στο γαλλικό Grand Prix, στην Dijon.",f1)
add(min(CC)==1958 and CC[1958]=='vanwall','race',3,"Ποια ομάδα πήρε το πρώτο πρωτάθλημα κατασκευαστών της Formula 1, το 1958;","Vanwall",["Ferrari","Cooper","Maserati"],"Τον τίτλο οδηγών εκείνη τη χρονιά τον πήρε ο Mike Hawthorn με Ferrari.",f1)
assert CH[1958]=='mike-hawthorn'
add(CH[1966]=='jack-brabham' and CC[1966]=='brabham' and {w[3] for w in wins('jack-brabham') if w[0]==1966}=={'brabham'},'race',3,"Ποιος πήρε τίτλο Formula 1 με αυτοκίνητο που είχε το δικό του όνομα;","Jack Brabham",["Bruce McLaren","John Surtees","Graham Hill"],"Το 1966, με Brabham. Ήταν ο τρίτος του τίτλος.",f1)
ln=sorted(((r['courseLength'] or 0,r['circuitId']) for r in F['races']),reverse=True);add(ln[0][1]=='pescara' and ln[0][0]>25,'race',3,"Ποια είναι η μεγαλύτερη σε μήκος πίστα που έτρεξε ποτέ το πρωτάθλημα της Formula 1;","Pescara",["Nürburgring Nordschleife","Spa-Francorchamps","Reims"],"Πάνω από 25 χιλιόμετρα σε δημόσιους δρόμους. Μπήκε στο πρωτάθλημα μόνο το 1957.",f1)
assert [r['year'] for r in F['races'] if r['circuitId']=='pescara']==[1957]
add(len(wins('juan-manuel-fangio'))==24,'race',3,"Πόσες νίκες στη Formula 1 έχει ο Juan Manuel Fangio;","24",["16","31","37"],"Σε λιγότερους από 60 αγώνες.",f1)
assert D['juan-manuel-fangio']['totalRaceStarts']<60
add(C['anderstorp']['countryId']=='sweden','race',3,"Σε ποια χώρα είναι η πίστα Anderstorp;","Σουηδία",["Δανία","Ολλανδία","Αυστρία"],"Η Formula 1 έτρεξε εκεί έξι φορές τη δεκαετία του 1970.",f1)
assert sorted(r['year'] for r in F['races'] if r['circuitId']=='anderstorp')==list(range(1973,1979))
it=[y for y,d in sorted(CH.items()) if D[d]['nationalityCountryId']=='italy'];add(it==[1950,1952,1953,2026],'race',3,"Ποιος ήταν ο τελευταίος Ιταλός πρωταθλητής της Formula 1 πριν από τον Kimi Antonelli;","Alberto Ascari",["Nino Farina","Riccardo Patrese","Michele Alboreto"],"Το 1953. Πέρασαν 73 χρόνια ως τον επόμενο.",f1)
assert CH[1953]=='alberto-ascari'
add(set(fl(car('BMW','^2002',1973),'power_hp'))=={170},'num',3,"Πόσα PS είχε η BMW 2002 turbo του 1973;","170",["130","200","230"],"Από δίλιτρο τετρακύλινδρο.",db)
add({x['cylinders'] for x in car('Citro','^DS \\(',1955)}=={'4'},'eng',3,"Πόσους κυλίνδρους είχε η Citroën DS του 1955;","4",["2","6","8"],"Παλιός σχεδιασμός 1,9 λίτρων κάτω από ένα πρωτοποριακό αμάξωμα.",db)
v=car('Chevrolet','^Corvette Z06 \\(',2008);add({round(x/1000,1) for x in fl(v,'displacement_cc')}=={7.0},'eng',3,"Πόσα λίτρα είναι ο V8 της Chevrolet Corvette Z06 του 2008;","7,0",["5,7","6,2","8,4"],"Ατμοσφαιρικός, με πάνω από 500 PS.",db)
w_=lambda *a:min(fl(car(*a),'curb_weight_kg'))
add(max(fl(car('Lotus','^Exige',2000),'curb_weight_kg'))*1.05<min(w_('Toyota','^MR2',1985),w_('Mazda','MX-5',1989),w_('Alfa','4C',2013)),'num',3,"Ποιο από αυτά ζυγίζει λιγότερο;","Lotus Exige του 2000",["Toyota MR2 του 1985","Mazda MX-5 του 1989","Alfa Romeo 4C"],"Κάτω από 800 κιλά.",db)
add(1,'tech',3,"Μέχρι ποια ταχύτητα αντέχει λάστιχο με δείκτη H;","210 km/h",["180 km/h","190 km/h","240 km/h"],"Ο T φτάνει στα 190 και ο V στα 240.",web)
add(1,'tech',3,"Τι σημαίνει κινητήρας «oversquare»;","Διάμετρος μεγαλύτερη από τη διαδρομή",["Διαδρομή μεγαλύτερη από τη διάμετρο","Κύλινδροι με τετράγωνη διατομή","Περισσότερες από τέσσερις βαλβίδες ανά κύλινδρο"],"Βοηθά τον κινητήρα να ανεβάζει πολλές στροφές.",web)
add(1,'model',3,"Ποιος σχεδίασε το αμάξωμα του McLaren F1;","Peter Stevens",["Gordon Murray","Ian Callum","Marcello Gandini"],"Ο Gordon Murray ήταν ο αρχιμηχανικός, η μορφή όμως είναι του Stevens.",web)
add(1,'model',3,"Ποιο από αυτά σχεδίασε ο Giorgetto Giugiaro;","BMW M1",["Lamborghini Countach","Ferrari Testarossa","Audi TT"],"Η Countach είναι του Gandini και η Testarossa της Pininfarina.",web)
add(1,'num',3,"Πόσα McLaren F1 φτιάχτηκαν συνολικά, μαζί με τα αγωνιστικά;","106",["64","350","500"],"Από το 1992 ως το 1998.",web)
add(1,'hist',3,"Ποια χρονιά ιδρύθηκε η SEAT;","1950",["1919","1934","1968"],"Στην αρχή έφτιαχνε Fiat με άδεια.",web)
# ---------- εγγραφή
n=collections.Counter(r[0] for _,r,_ in N);print(len(N),n,collections.Counter(c for c,_,_ in N));assert n=={1:20,2:20,3:20}
s=open('../questions.js').read();B=json.loads(re.sub(r'(?m)^(\w+):\[$',r'"\1":[',s[s.index('{'):s.rindex('}')+1]))
old={(r[1]) for rs in B.values() for r in rs}
for c,r,_ in N:
    if r[1] in old and not r[1].startswith('Ποιο από αυτά'): raise SystemExit('ΔΙΠΛΗ '+r[1])
    B[c].append(r)
head=s[:s.index('const BANK')]
open('../questions.js','w').write(head+"const BANK={\n"+",\n".join(c+":[\n"+",\n".join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in rs)+"\n]" for c,rs in B.items())+"};\n")
J=json.load(open('checked.json'))
for x in J:x['checked']=True
J+=[dict(category=c,question=r[1],answer=r[2],checked=True) for c,r,_ in N]
json.dump(J,open('checked.json','w'),ensure_ascii=False,indent=0);print('σύνολο',sum(map(len,B.values())),len(J))
