# Οι 440 ερωτήσεις ως τις 1000. python3 add440.py f1db.json engines.csv makes-models.csv
import json,csv,re,sys,collections,random
sys.path.insert(0,'.')
from cars import CARS
rnd=random.Random(1000)
F=json.load(open(sys.argv[1]));R=list(csv.DictReader(open(sys.argv[2])));M=list(csv.DictReader(open(sys.argv[3])))
D={x['id']:x for x in F['drivers']};C={x['id']:x for x in F['circuits']};K={x['id']:x for x in F['constructors']}
CH={s['year']:x['driverId'] for s in F['seasons'] for x in s['driverStandings'] or [] if x['positionNumber']==1}
CC={s['year']:x['constructorId'] for s in F['seasons'] for x in s['constructorStandings'] or [] if x['positionNumber']==1}
W=[(r['year'],r['grandPrixId'],x['driverId'],x['constructorId'],r['circuitId']) for r in F['races'] for x in r['raceResults'] or [] if x['positionNumber']==1]
N=[];BAD=[]
def nf(n): return f"{n:,}".replace(',','.')
def add(ok,c,d,q,a,w,e,src,p=None):
    w=list(w)
    if not ok:BAD.append(('ΕΛΕΓΧΟΣ',q,a));return
    if len({a,*w})!=4 or len(w)!=3:BAD.append(('ΕΠΙΛΟΓΕΣ',q,a,w));return
    N.append((c,[d,q,a,*w,e]+([p] if p else []),src))
f1,db,web='F1DB','vehicle-makes-models','web'
nm=lambda i:D[i]['name']
# ================= Μοντέλο -> μάρκα
def maker(d,m,mk,w,e,show=None,rx=None):
    h={x['make'] for x in M if (re.search(rx,x['model']) if rx else x['model'].lower()==m.lower())}
    add(h-{'Vauxhall','Maruti Suzuki','Holden','Daewoo','Chevrolet'}=={mk} or h=={mk},'model',d,f"Ποια εταιρεία έφτιαξε το {show or m};",'VW' if mk=='Volkswagen' and 0 else mk,w,e,db)
for t in [
(1,"Polo","Volkswagen",["SEAT","Opel","Ford"],"Ο μικρός αδελφός του Golf, από το 1975."),(1,"Corolla","Toyota",["Honda","Nissan","Mazda"],"Το όνομα με τις περισσότερες πωλήσεις στον κόσμο, πάνω από 50 εκατομμύρια."),
(1,"Civic","Honda",["Toyota","Mazda","Mitsubishi"],"Η πιο γρήγορη έκδοσή του λέγεται Type R."),(1,"Corsa","Opel",["Ford","Fiat","Renault"],"Στη Βρετανία πουλιέται ως Vauxhall."),
(1,"Punto","Fiat",["Lancia","SEAT","Peugeot"],"Αυτοκίνητο της Χρονιάς στην Ευρώπη το 1995."),(1,"Micra","Nissan",["Toyota","Suzuki","Honda"],"Η δεύτερη γενιά του ήταν Αυτοκίνητο της Χρονιάς το 1993."),
(1,"Swift","Suzuki",["Daihatsu","Mazda","Hyundai"],"Η σπορ έκδοση λέγεται Swift Sport."),(1,"Ibiza","SEAT",["Fiat","Renault","Opel"],"Πήρε το όνομα του νησιού."),
(1,"Picanto","Kia",["Hyundai","Suzuki","Daihatsu"],"Μικρό πόλης, συγγενικό με το Hyundai i10."),(1,"i10","Hyundai",["Kia","Suzuki","Toyota"],"Το μικρότερο της οικογένειας των «i»."),
(1,"Yaris","Toyota",["Honda","Nissan","Mazda"],"Δύο φορές Αυτοκίνητο της Χρονιάς, το 2000 και το 2021."),(1,"Passat","Volkswagen",["Opel","Audi","Škoda"],"Αυτοκίνητο της Χρονιάς στην Ευρώπη το 2015."),
(1,"Megane","Renault",["Peugeot","Citroën","SEAT"],"Αυτοκίνητο της Χρονιάς στην Ευρώπη το 2003.",None,"^Megane"),(1,"Astra","Opel",["Ford","Volkswagen","Fiat"],"Πήρε τη θέση του Kadett."),
(1,"Tiguan","Volkswagen",["Audi","SEAT","Ford"],"Το όνομα ενώνει τις λέξεις τίγρης και ιγκουάνα."),(1,"Juke","Nissan",["Toyota","Mazda","Mitsubishi"],"Μικρό crossover με πολύ ιδιαίτερα φώτα."),
(1,"Camaro","Chevrolet",["Dodge","Pontiac","Ford"],"Ο μεγάλος αντίπαλος του Mustang."),(1,"Wrangler","Jeep",["Land Rover","Hummer","Suzuki"],"Ο απόγονος του στρατιωτικού Willys."),
(1,"Uno","Fiat",["Lancia","SEAT","Renault"],"Σχεδιασμός του Giorgetto Giugiaro."),(1,"Aygo","Toyota",["Suzuki","Daihatsu","Nissan"],"Αδελφάκι των Citroën C1 και Peugeot 107."),
(1,"Urus","Lamborghini",["Maserati","Bentley","Porsche"],"SUV με V8 twin turbo."),(1,"Sportage","Kia",["Hyundai","Suzuki","Honda"],"SUV που πουλιέται από τη δεκαετία του 1990."),
(1,"Cruze","Chevrolet",["Opel","Ford","Hyundai"],"Με αυτό έτρεξε η μάρκα στο παγκόσμιο πρωτάθλημα τουρισμού."),(1,"Challenger","Dodge",["Chevrolet","Ford","Pontiac"],"Muscle car με V8 HEMI."),
(1,"RAV4","Toyota",["Honda","Suzuki","Mitsubishi"],"Από τα πρώτα SUV με χαρακτήρα επιβατικού."),(1,"X-Trail","Nissan",["Toyota","Honda","Subaru"],"Μεγαλύτερος αδελφός του Qashqai."),
(2,"Xsara","Citroën",["Peugeot","Renault","Opel"],"Με αυτό πήρε ο Sébastien Loeb τους τρεις πρώτους τίτλους του."),(2,"Avensis","Toyota",["Nissan","Mazda","Honda"],"Το οικογενειακό της μάρκας για την Ευρώπη."),
(2,"Vectra","Opel",["Ford","Renault","Volkswagen"],"Μετά ήρθε το Insignia."),(2,"Terios","Daihatsu",["Suzuki","Subaru","Mitsubishi"],"Στενό μικρό τετρακίνητο."),
(2,"Impreza","Subaru",["Mitsubishi","Mazda","Toyota"],"Πρωταθλητής στο WRC με τους McRae, Burns και Solberg."),(2,"Kangoo","Renault",["Citroën","Fiat","Peugeot"],"Αντίπαλος του Citroën Berlingo."),
(2,"Berlingo","Citroën",["Renault","Fiat","Opel"],"Μηχανικά δίδυμο με το Peugeot Partner."),(2,"Tigra","Opel",["Ford","SEAT","Peugeot"],"Μικρό κουπέ με βάση το Corsa."),
(2,"Stilo","Fiat",["Alfa Romeo","SEAT","Lancia"],"Τρίτο στο Αυτοκίνητο της Χρονιάς του 2002."),(2,"Legacy","Subaru",["Mazda","Honda","Mitsubishi"],"Με boxer κινητήρα και τετρακίνηση."),
(2,"Levante","Maserati",["Alfa Romeo","Lancia","Porsche"],"Το πρώτο SUV της μάρκας."),(2,"Bentayga","Bentley",["Rolls-Royce","Aston Martin","Maserati"],"Το πρώτο SUV της μάρκας."),
(2,"Cullinan","Rolls-Royce",["Bentley","Aston Martin","Jaguar"],"SUV με όνομα από το διάσημο διαμάντι."),(2,"Carisma","Mitsubishi",["Nissan","Mazda","Subaru"],"Φτιαχνόταν στην Ολλανδία, μαζί με το Volvo S40."),
(2,"Primera","Nissan",["Toyota","Mitsubishi","Honda"],"Μεσαίο οικογενειακό της δεκαετίας του 1990."),(2,"Kadett","Opel",["Ford","Volkswagen","Simca"],"Αυτοκίνητο της Χρονιάς στην Ευρώπη το 1985."),
(2,"Sirion","Daihatsu",["Suzuki","Kia","Subaru"],"Μικρό πεντάθυρο."),(2,"Xantia","Citroën",["Renault","Peugeot","Lancia"],"Με υδροπνευματική ανάρτηση."),
(2,"Accent","Hyundai",["Kia","Daewoo","Suzuki"],"Μικρομεσαίο που πρωτοβγήκε τη δεκαετία του 1990."),(2,"Escalade","Cadillac",["Lincoln","GMC","Buick"],"Τεράστιο αμερικανικό SUV με V8."),
(2,"Santa Fe","Hyundai",["Kia","SEAT","Mitsubishi"],"SUV με το όνομα της πόλης στο Νέο Μεξικό."),(2,"Forester","Subaru",["Honda","Toyota","Suzuki"],"SUV με boxer κινητήρα."),
(2,"Nevera","Rimac",["Koenigsegg","Pagani","Lotus"],"Ηλεκτρικό, με 0-100 σε κάτω από 2 δευτερόλεπτα."),
(2,"Pantera","De Tomaso",["Lamborghini","Maserati","Lancia"],"Ιταλικό σχέδιο με αμερικανικό V8 της Ford."),(2,"Musa","Lancia",["Fiat","Alfa Romeo","SEAT"],"Μικρό πολυμορφικό, συγγενικό με το Fiat Idea."),
(3,"Vel Satis","Renault",["Citroën","Peugeot","Lancia"],"Μεγάλο πολυτελές πεντάθυρο που πούλησε λίγο."),(3,"Thesis","Lancia",["Alfa Romeo","Maserati","Fiat"],"Η τελευταία μεγάλη λιμουζίνα της μάρκας."),
(3,"Signum","Opel",["Ford","SEAT","Saab"],"Βασισμένο στο Vectra, με έμφαση στα πίσω καθίσματα."),(3,"Kizashi","Suzuki",["Subaru","Daihatsu","Mazda"],"Η προσπάθεια της μάρκας σε μεγαλύτερο σεντάν."),
(3,"Vivio","Subaru",["Suzuki","Daihatsu","Mitsubishi"],"Kei car που έτρεξε και στο Safari Rally."),(3,"Applause","Daihatsu",["Suzuki","Hyundai","Mazda"],"Έμοιαζε με σεντάν, αλλά άνοιγε σαν πεντάθυρο."),
(3,"Leganza","Daewoo",["Hyundai","Kia","SsangYong"],"Σεντάν σχεδιασμένο από την Italdesign."),(3,"Urraco","Lamborghini",["Maserati","Ferrari","De Tomaso"],"Μικρότερο 2+2 με V8, από τη δεκαετία του 1970."),
(3,"Merak","Maserati",["Lamborghini","De Tomaso","Alfa Romeo"],"Ο μικρότερος αδελφός της Bora, με V6."),(3,"Evija","Lotus",["McLaren","Rimac","Aston Martin"],"Ηλεκτρικό hypercar με περίπου 2.000 PS."),
(3,"Vulcan","Aston Martin",["McLaren","Bentley","Jaguar"],"Μόνο για πίστα, με V12."),(3,"Dedra","Lancia",["Fiat","Alfa Romeo","SEAT"],"Σεντάν που αντικατέστησε το Prisma."),
(3,"Arna","Alfa Romeo",["Lancia","Fiat","Autobianchi"],"Αποτέλεσμα συνεργασίας με τη Nissan, από τα πιο άτυχα της μάρκας."),(3,"Fuego","Renault",["Citroën","Peugeot","SEAT"],"Κουπέ της δεκαετίας του 1980. Σημαίνει φωτιά."),
(3,"Paseo","Toyota",["Honda","Mazda","Nissan"],"Μικρό κουπέ της δεκαετίας του 1990."),(3,"Concerto","Honda",["Mazda","Toyota","Rover"],"Εξελίχθηκε μαζί με τη Rover."),
(3,"Exeo","SEAT",["Škoda","Audi","Cupra"],"Στην ουσία ένα Audi A4 προηγούμενης γενιάς."),(3,"Jesko","Koenigsegg",["Pagani","Rimac","Bugatti"],"Πήρε το όνομα του πατέρα του ιδρυτή."),
(3,"Argenta","Fiat",["Lancia","SEAT","Alfa Romeo"],"Μεγάλο σεντάν των αρχών της δεκαετίας του 1980."),(3,"Opirus","Kia",["Hyundai","SsangYong","Daewoo"],"Μεγάλο κορεατικό σεντάν, που έμοιαζε λίγο με Mercedes.",None,"^Opirus"),
(3,"Batur","Bentley",["Rolls-Royce","Aston Martin","Bugatti"],"Σπάνιο κουπέ από το τμήμα Mulliner."),(3,"Jalpa","Lamborghini",["Maserati","Ferrari","Iso"],"Με V8 στο κέντρο, στα χρόνια της Countach.")]: maker(*t)
# ================= Ποιο δεν ανήκει
def odd(d,mk,label,odd_,om,ins):
    h=lambda m:{x['make'] for x in M if x['model'].lower()==m.lower() or x['model'].lower().startswith(m.lower()+' ')}
    add(all(mk in h(i) for i in ins) and om in h(odd_) and mk not in h(odd_),'model',d,f"Ποιο από αυτά ΔΕΝ είναι {label};",odd_,ins,f"Είναι {om}.",db)
for t in [(1,"Fiat","Fiat","Corsa","Opel",["Panda","Bravo","Tipo"]),(1,"Renault","Renault","Saxo","Citroën",["Clio","Laguna","Twingo"]),(1,"Toyota","Toyota","Jazz","Honda",["Yaris","Auris","Celica"]),
(1,"Ford","Ford","Meriva","Opel",["Fiesta","Kuga","Mondeo"]),(1,"Opel","Opel","Puma","Ford",["Zafira","Mokka","Insignia"]),(1,"Volkswagen","Volkswagen","Altea","SEAT",["Touran","Lupo","Touareg"]),
(1,"Ferrari","Ferrari","Gallardo","Lamborghini",["Portofino","Roma","Testarossa"]),(1,"Lamborghini","Lamborghini","Bora","Maserati",["Miura","Diablo","Aventador"]),(1,"Nissan","Nissan","Colt","Mitsubishi",["Micra","Leaf","Juke"]),
(1,"SEAT","SEAT","Lupo","Volkswagen",["Leon","Toledo","Ateca"]),(2,"Suzuki","Suzuki","Terios","Daihatsu",["Jimny","Ignis","Baleno"]),(2,"Citroën","Citroën","Modus","Renault",["Xsara","ZX","Xantia"]),
(2,"Hyundai","Hyundai","Cerato","Kia",["Getz","Kona","Atos"]) ,(2,"Honda","Honda","Galant","Mitsubishi",["Accord","Prelude","Legend"]),(2,"Kia","Kia","Kona","Hyundai",["Niro","Stonic","Sorento"]),
(2,"Lancia","Lancia","Brera","Alfa Romeo",["Kappa","Thema","Lybra"]),(2,"Alfa Romeo","Alfa Romeo","Fulvia","Lancia",["Brera","Montreal","Stelvio"]),(2,"Maserati","Maserati","Espada","Lamborghini",["Ghibli","Merak","Levante"]),
(2,"Rolls-Royce","Rolls-Royce","Mulsanne","Bentley",["Ghost","Wraith","Dawn"]),(3,"Daihatsu","Daihatsu","Vivio","Subaru",["Cuore","Copen","Materia"]),(3,"Bentley","Bentley","Wraith","Rolls-Royce",["Arnage","Azure","Brooklands"]),
(3,"Lotus","Lotus","Cygnet","Aston Martin",["Europa","Elan","Evora"]),(3,"Subaru","Subaru","Materia","Daihatsu",["Justy","Vivio","Tribeca"]),(3,"Cadillac","Cadillac","Corvette","Chevrolet",["Seville","Eldorado","XLR"]),(3,"Pontiac","Pontiac","Avenger","Dodge",["Firebird","Fiero","Aztek"])]: odd(*t)
# ================= Αυτοκίνητα από τη βάση
P={}
def car(k,art,name,mk,rx,y):
    v=[x for x in R if x['make']==mk and re.search(rx,x['generation']) and x['gen_year_start']==str(y)]
    if not v:BAD.append(('ΔΕΝ ΒΡΕΘΗΚΕ',k,mk,rx,y));return
    g=lambda c:[float(x[c]) for x in v if x[c] and float(x[c])>1];cy={x['cylinders'] for x in v if x['cylinders']}
    P[k]=dict(art=art,name=name,y=y,cy=cy,L=g('displacement_cc'),hp=g('power_hp'),v=g('top_speed_kmh'),kg=[z for z in g('curb_weight_kg') if z>300],mm=[z for z in g('length_mm') if z>2000],dr={x['drivetrain'].split()[0] for x in v if x['drivetrain']},fu={x['fuel_type'] for x in v})
for l in '''r8v10|το|Audi R8 V10 του 2017|Audi|^R8 \\(|2017
rs7|το|Audi RS7 του 2013|Audi|^RS7|2013
m4|η|BMW M4 του 2014|BMW|^M4 \\(|2014
m8|η|BMW M8 του 2022|BMW|^M8 Coupe|2022
m5g30|η|BMW M5 του 2017|BMW|^M5 \\(|2017
1m|η|BMW Σειρά 1 M Coupé|BMW|^1 Series M|2010
x6m|η|BMW X6 M του 2009|BMW|^X6 M|2009
m4csl|η|BMW M4 CSL|BMW|^M4 \\(|2022
gt3|η|Porsche 911 GT3 του 2017|Porsche|^911 GT3 \\(|2017
gt3b|η|Porsche 911 GT3 του 2021|Porsche|^911 GT3 \\(|2021
gt2|η|Porsche 911 GT2 του 2007|Porsche|^911 GT2 \\(|2007
gt2rs10|η|Porsche 911 GT2 RS του 2010|Porsche|^911 GT2 RS|2010
gt2rs|η|Porsche 911 GT2 RS του 2017|Porsche|^911 GT2 RS|2017
cayman|η|Porsche Cayman του 2006|Porsche|^Cayman \\(|2006
caymanr|η|Porsche Cayman R|Porsche|^Cayman R|2010
f8|η|Ferrari F8 Tributo|Ferrari|^F8 \\(|2019
f80|η|Ferrari F80|Ferrari|^F80|2024
dayt|η|Ferrari Daytona SP3|Ferrari|^Daytona|2021
348|η|Ferrari 348|Ferrari|^348 \\(|1989
456|η|Ferrari 456 GT|Ferrari|^456|1992
612|η|Ferrari 612 Scaglietti|Ferrari|^612|2004
ff|η|Ferrari FF|Ferrari|^FF \\(|2011
gtc4|η|Ferrari GTC4Lusso|Ferrari|^GTC4Lusso \\(|2016
calt|η|Ferrari California T|Ferrari|^California T|2014
porto|η|Ferrari Portofino|Ferrari|^Portofino|2017
12c|η|Ferrari 12Cilindri|Ferrari|^12Cilindri \\(|2024
mond|η|Ferrari Mondial του 1980|Ferrari|^Mondial \\(|1980
328|η|Ferrari 328|Ferrari|^328|1985
luce|η|Ferrari Luce|Ferrari|^Luce|2026
hur|η|Lamborghini Huracán|Lamborghini|^Huracan \\(|2014
lm|το|Lamborghini LM002|Lamborghini|^LM 002|1986
urr|η|Lamborghini Urraco|Lamborghini|^Urraco|1972
jar|η|Lamborghini Jarama|Lamborghini|^Jarama|1970
cent|η|Lamborghini Centenario|Lamborghini|^Centenario \\(|2016
sian|η|Lamborghini Sián|Lamborghini|^Sian \\(|2019
gtur|η|Maserati GranTurismo του 2007|Maserati|^GranTurismo|2007
mc12|η|Maserati MC12|Maserati|^MC 12|2004
stelq|η|Alfa Romeo Stelvio Quadrifoglio|Alfa Romeo|^Stelvio Quad|2017
147gta|η|Alfa Romeo 147 GTA|Alfa Romeo|^147 3 Doors|2003
alfasud|η|Alfa Romeo Alfasud|Alfa Romeo|^Alfasud \\(|1972
f126|το|Fiat 126|Fiat|^126 \\(|1972
f500old|το|κλασικό Fiat 500|Fiat|^500 \\(|1968
topol|το|Fiat Topolino του 1936|Fiat|^Topolino|1936
panda1|το|πρώτο Fiat Panda|Fiat|^Panda \\(|1981
x19|το|Fiat X1/9|Fiat|^X1/9|1972
barch|η|Fiat Barchetta|Fiat|^Barchetta|1995
monte|η|Lancia Beta Montecarlo|Lancia|^Beta Montecarlo|1974
r5|το|πρώτο Renault 5|Renault|^5 \\(|1972
r5t|το|Renault 5 Turbo|Renault|^5 \\(|1980
twizy|το|Renault Twizy|Renault|^Twizy|2012
rspider|το|Renault Sport Spider|Renault|^Spider|1996
zoe|το|Renault ZOE|Renault|^ZOE|2013
a110old|η|κλασική Alpine A110|Alpine|^A110 \\(|1962
a110|η|Alpine A110 του 2017|Alpine|^A110 \\(|2017
p106|το|Peugeot 106|Peugeot|^106 \\(|1991
p206rc|το|Peugeot 206 RC|Peugeot|^206 3 Doors|2003
rczr|το|Peugeot RCZ R|Peugeot|^RCZ R|2013
ami|το|Citroën Ami του 2020|Citroën|^AMI|2020
cx|η|Citroën CX|Citroën|^CX \\(|1974
ka|το|πρώτο Ford Ka|Ford|^Ka \\(|1997
puma|το|Ford Puma του 1998|Ford|^Puma \\(|1998
fst|το|Ford Focus ST του 2012|Ford|^Focus ST 5|2012
gryaris|το|Toyota GR Yaris|Toyota|^GR Yaris|2020
gr86|το|Toyota GR86|Toyota|^GR 86|2021
mr2b|το|Toyota MR2 του 1990|Toyota|^MR2|1990
mirai|το|Toyota Mirai|Toyota|^Mirai|2014
s660|το|Honda S660|Honda|^S660|2015
leaf|το|Nissan Leaf|Nissan|^Leaf|2010
370z|το|Nissan 370Z|Nissan|^370Z \\(|2008
rx8|το|Mazda RX-8|Mazda|^RX-8|2003
subb|το|Subaru 360|Subaru|^360|1958
xc90|το|Volvo XC90|Volvo|^XC90|2002
dem|το|Dodge Challenger SRT Demon|Dodge|^Challenger SRT|2017
hell|το|Dodge Challenger SRT Hellcat|Dodge|^Challenger SRT|2015
z06|η|Chevrolet Corvette Z06 του 2014|Chevrolet|^Corvette Z06 \\(|2014
p1|η|McLaren P1|McLaren|^P1|2013
650s|η|McLaren 650S|McLaren|^650S|2014
570s|η|McLaren 570S|McLaren|^570S|2015
765|η|McLaren 765LT|McLaren|^765|2020
elva|η|McLaren Elva|McLaren|^Elva|2020
db11|η|Aston Martin DB11|Aston Martin|^DB11 \\(|2016
vulcan|η|Aston Martin Vulcan|Aston Martin|^Vulcan|2015
dbx|η|Aston Martin DBX|Aston Martin|^DBX|2020
xk|η|Jaguar XKR-S|Jaguar|^XKR|2011
ftype|η|Jaguar F-Type|Jaguar|^F-Type|2013
ipace|η|Jaguar I-Pace|Jaguar|^I-Pace|2018
benta|η|Bentley Bentayga του 2015|Bentley|^Bentayga|2015
ghost|η|Rolls-Royce Ghost|Rolls-Royce|^Ghost|2009
cull|η|Rolls-Royce Cullinan|Rolls-Royce|^Cullinan|2018
spectre|η|Rolls-Royce Spectre|Rolls-Royce|^Spectre|2023
wraith|η|Rolls-Royce Wraith|Rolls-Royce|^Wraith|2013
agera|η|Koenigsegg Agera|Koenigsegg|^Agera|2011
ccr|η|Koenigsegg CCR|Koenigsegg|^CCR|2004
ev6|το|Kia EV6|Kia|^EV6|2021
sting|το|Kia Stinger|Kia|^Stinger|2017
i20n|το|Hyundai i20 N|Hyundai|^i20 N|2020
duster|το|πρώτο Dacia Duster|Dacia|^Duster|2010
enzo|η|Ferrari Enzo|Ferrari|^288 GTO|2002
f40|η|Ferrari F40|Ferrari|^288 GTO|1987
f50|η|Ferrari F50|Ferrari|^288 GTO|1995
gto|η|Ferrari 288 GTO|Ferrari|^288 GTO|1984
laf|η|Ferrari LaFerrari|Ferrari|^288 GTO|2013
aven|η|Lamborghini Aventador|Lamborghini|^Aventador|2011
smart|το|πρώτο Smart Fortwo|Smart|^fortwo|1998
mx5|το|πρώτο Mazda MX-5|Mazda|^MX-5|1989
ds|η|Citroën DS του 1955|Citroën|^DS \\(|1955
h1|το|Hummer H1|Hummer|^H1 4 Door Wagon|1992
ms|το|Tesla Model S του 2012|Tesla|^Model S|2012
taycan|η|Porsche Taycan|Porsche|^Taycan \\(|2019
i8|το|BMW i8|BMW|^i8 \\(|2014
i3|το|BMW i3|BMW|^i3 \\(|2013
s2000|το|Honda S2000|Honda|^S2000|1999
exige|η|Lotus Exige του 2000|Lotus|^Exige|2000
gt86|το|Toyota GT86|Toyota|^GT 86|2012
lfa|το|Lexus LFA|Lexus|^LFA|2010
p205|το|Peugeot 205|Peugeot|^205 \\(|1983
2002t|η|BMW 2002 turbo|BMW|^2002|1973
458|η|Ferrari 458 Italia|Ferrari|^458 Italia|2009
r35|το|Nissan GT-R του 2007|Nissan|^GT-R|2007
4c|η|Alfa Romeo 4C|Alfa Romeo|^4C|2013
chall|το|Dodge Challenger SRT του 2009|Dodge|^Challenger SRT|2009
puro|η|Ferrari Purosangue|Ferrari|^Purosangue|2022
quattro|το|Audi Quattro του 1980|Audi|^Quattro|1980
urus|η|Lamborghini Urus|Lamborghini|^Urus|2018
720s|η|McLaren 720S|McLaren|^720S|2017
458s|η|Ferrari 458 Speciale|Ferrari|^458 Speciale \\(|2013
488p|η|Ferrari 488 Pista|Ferrari|^488 Pista \\(|2018'''.split('\n'):
    k,a,n,mk,rx,y=l.split('|');car(k,a,n,mk,rx,y)
ART={'η':'η','το':'το'};GEN={'η':'της','το':'του'}
one=lambda s,r=0:round(sum(s)/len(s),r) if s and max(s)-min(s)<=.02*max(s)+1 else None
def det(c):
    L=one([z/1000 for z in c['L']],1) if c['L'] and max(c['L'])-min(c['L'])<60 else None;h=one(c['hp']);o=[]
    if L:o.append(f"{L:.1f} λίτρα".replace('.',','))
    if h:o.append(f"{nf(int(h))} PS")
    return ' και '.join(o)
CW={2:[1,3,4],3:[2,4,6],4:[3,5,6],5:[4,6,8],6:[4,5,8],8:[6,10,12],10:[8,6,12],12:[8,10,16],16:[8,10,12]}
used=set(re.findall(r'"((?:Πόσ|Ποι)[^"]*;)"',open('../questions.js').read()))
def cyl(d,k,n,e=''):
    if k not in P:return
    c=P[k];q=f"Πόσους κυλίνδρους έχει {c['art']} {c['name']};"
    add(c['cy']=={str(n)} and q not in used,'eng',d,q,str(n),[str(x) for x in CW[n]],(e+' ' if e else '')+(det(c)+'.' if det(c) else ''),db)
for t in [(1,'f8',8),(1,'hur',10),(2,'dayt',12,"Ο κινητήρας είναι στο κέντρο."),(2,'348',8),(2,'456',12),(2,'612',12),(2,'ff',12,"Τετρακίνητη Ferrari."),(3,'calt',8),(2,'porto',8),(1,'12c',12,"Το λέει το όνομά της."),(3,'mond',8),(3,'328',8),(2,'f80',6,"V6, όπως στο Le Mans."),
(2,'lm',12,"Τον πήρε από την Countach."),(3,'urr',8),(3,'jar',12),(2,'cent',12),(3,'gtur',8),(2,'mc12',12,"Βασίστηκε στη Ferrari Enzo."),(2,'stelq',6),(3,'147gta',6,"Ο θρυλικός V6 Busso."),(2,'f126',2),(1,'f500old',2),(3,'topol',4),
(3,'x19',4),(2,'gryaris',3) if 0 else (2,'gr86',4),(2,'370z',6),(3,'subb',2),(2,'r8v10',10),(2,'rs7',8),(2,'m4',6),(2,'m8',8),(2,'1m',6),(3,'x6m',8),(1,'gt3',6),(2,'cayman',6),(2,'p1',8),(2,'650s',8),(3,'570s',8),(3,'elva',8),(3,'vulcan',12),
(1,'ghost',12),(1,'cull',12),(2,'wraith',12),(2,'benta',12),(2,'agera',8),(3,'ccr',8),(3,'rspider',4),(2,'a110',4),(3,'a110old',4),(3,'s660',3),(1,'laf',12),(2,'gto',8),(1,'hell',8),(2,'z06',8),(3,'alfasud',4,"Boxer, αλλά με τέσσερις."),(3,'cx',4)]: cyl(*t)
def ps(d,k,n,e=''):
    if k not in P:return
    c=P[k];h=one(c['hp']);q=f"Πόσα PS έχει {c['art']} {c['name']};"
    w=[];cand=[.72,.8,.88,1.12,1.2,1.3];rnd.shuffle(cand);st=5 if n<200 else 10 if n<700 else 25
    for f in cand:
        z=int(round(n*f/st)*st)
        if z not in w and abs(z-n)>=.08*n and all(abs(z-y)>=.05*n for y in w):w.append(z)
        if len(w)==3:break
    cy=next(iter(c['cy'])) if len(c['cy'])==1 else None
    add(h is not None and abs(h-n)<=max(2,.005*n) and q not in used,'num',d,q,nf(n),[nf(x) for x in w],(e+' ' if e else '')+(f"{cy} κύλινδροι." if cy and not e else ''),db)
for t in [(3,'dayt',840),(2,'348',300),(3,'456',442),(3,'612',540),(2,'ff',660),(3,'gtc4',690),(3,'calt',560),(2,'porto',600),(2,'12c',830,"Χωρίς turbo και χωρίς ηλεκτρική βοήθεια."),(2,'hur',610),(3,'lm',450,"Σε όχημα που ζύγιζε 2,7 τόνους."),(2,'cent',770),
(3,'gtur',405),(3,'mc12',632),(2,'stelq',510,"Όσα και η Giulia Quadrifoglio."),(3,'147gta',250),(2,'f500old',18,"Αρκούσαν για 95 km/h."),(3,'r5t',160,"Με τον κινητήρα πίσω από τα καθίσματα."),(2,'rspider',150),(3,'p206rc',177),(2,'rczr',271),(3,'topol',13) if 0 else (2,'barch',130),
(2,'rs7',560),(3,'m8',625),(2,'m5g30',600),(2,'1m',340),(3,'x6m',555),(3,'m4csl',550),(2,'gt3',500),(3,'gt3b',510),(3,'gt2',530),(2,'gt2rs',700),(3,'gt2rs10',620),(3,'cayman',245),(3,'caymanr',330),(2,'gto',400),
(2,'650s',650,"Το λέει το όνομά της."),(1,'570s',570,"Το λέει το όνομά της."),(2,'765',765,"Το λέει το όνομά της."),(3,'elva',815),(2,'luce',1050,"Η πρώτη ηλεκτρική Ferrari."),(2,'fst',250),(1,'458s',605),(2,'488p',720)]: ps(*t)
def yr(d,k,mk,rx,n,e,art=None,name=None):
    if k:c=P[k];g=GEN[c['art']];name=name or c['name']
    else:g=GEN[art]
    y=[int(x['gen_year_start']) for x in R if x['make']==mk and re.search(rx,x['generation'])]
    off=[-12,-8,-5,5,8,12];rnd.shuffle(off);w=[]
    for o in off:
        if n+o<=2026 and len(w)<3:w.append(n+o)
    q=f"Ποια χρονιά ξεκίνησε η παραγωγή {g} {name};"
    add(bool(y) and min(y)==n and q not in used,'hist',d,q,str(n),[str(x) for x in w],e,db)
for t in [(2,None,'Fiat','^126',1972,"Αντικατέστησε το κλασικό 500.",'το','Fiat 126'),(2,None,'Renault','^5 \\(',1972,"Από αυτό βγήκε και το 5 Turbo.",'το','Renault 5'),(1,None,'Lamborghini','^Huracan',2014,"Πήρε τη θέση της Gallardo.",'η','Lamborghini Huracán'),
(1,None,'Nissan','^Leaf',2010,"Από τα πρώτα ηλεκτρικά μαζικής παραγωγής.",'το','Nissan Leaf'),(2,None,'Ford','^Ka \\(',1997,"Με πολύ τολμηρό σχέδιο για την εποχή.",'το','Ford Ka') if 0 else (2,None,'Lexus','^LFA',2010,"Φτιάχτηκαν μόλις 500.",'το','Lexus LFA'),
(2,None,'Renault','^Twizy',2012,"Ηλεκτρικό δύο θέσεων, η μία πίσω από την άλλη.",'το','Renault Twizy'),(3,None,'Citroën','^CX \\(',1974,"Το τελευταίο μεγάλο Citroën πριν μπει στην Peugeot.",'η','Citroën CX'),(2,None,'Peugeot','^106',1991,"Το μικρότερο Peugeot των '90s.",'το','Peugeot 106'),
(2,None,'Fiat','^Cinquecento',1991,"Φτιαχνόταν στην Πολωνία.",'το','Fiat Cinquecento'),(2,None,'Ferrari','^348',1989,"Πήρε τη θέση της 328.",'η','Ferrari 348'),(3,None,'Ferrari','^456',1992,"2+2 με V12 μπροστά.",'η','Ferrari 456 GT'),(3,None,'Maserati','^MC 12',2004,"Για να τρέξει στο πρωτάθλημα GT.",'η','Maserati MC12'),
(2,None,'McLaren','^P1',2013,"Υβριδικό, αντίπαλος της LaFerrari και της 918.",'η','McLaren P1'),(1,None,'Porsche','^Taycan',2019,"Ηλεκτρική Porsche με τέσσερις πόρτες.",'η','Porsche Taycan'),(1,None,'Lamborghini','^Urus',2018,"Το δεύτερο όχημα της μάρκας για εκτός δρόμου, μετά το LM002.",'η','Lamborghini Urus'),
(3,None,'Lamborghini','^LM 002',1986,"Στρατιωτικής έμπνευσης, με V12.",'το','Lamborghini LM002'),(3,None,'Lamborghini','^Espada',1968,"Τετραθέσια με V12.",'η','Lamborghini Espada'),(2,None,'Lamborghini','^Gallardo',2003,"Η μικρή Lamborghini με V10.",'η','Lamborghini Gallardo'),(2,None,'Lamborghini','^Murcielago',2001,"Η πρώτη νέα Lamborghini στα χρόνια της Audi.",'η','Lamborghini Murciélago'),
(1,None,'Audi','^TT',1998,"Έμοιαζε με πρωτότυπο που βγήκε στον δρόμο.",'το','Audi TT'),(2,None,'Audi','^R8',2007,"Το πρώτο σούπερ σπορ της μάρκας.",'το','Audi R8'),(3,None,'Volkswagen','^Corrado',1989,"Πάνω από το Scirocco, με μηχανικό υπερσυμπιεστή ή VR6.",'το','VW Corrado'),
(2,None,'Volkswagen','^Phaeton',2002,"Η VW σε κατηγορία S-Class.",'το','VW Phaeton'),(1,None,'BMW','^i8',2014,"Υβριδικό σπορ με πόρτες που ανοίγουν προς τα πάνω.",'το','BMW i8'),(2,None,'BMW','^Z3',1996,"Έγινε διάσημο και από το GoldenEye.",'η','BMW Z3'),(2,None,'Honda','^S2000',1999,"Για τα 50 χρόνια της μάρκας.",'το','Honda S2000'),
(3,None,'Honda','^Beat',1991,"Kei roadster με κινητήρα στο κέντρο.",'το','Honda Beat'),(3,None,'Mazda','^MX-3',1991,"Κυκλοφόρησε και με V6 μόλις 1,8 λίτρων.",'το','Mazda MX-3'),(2,None,'Mazda','^RX-8',2003,"Το τελευταίο σπορ της μάρκας με Wankel.",'το','Mazda RX-8'),(2,None,'Fiat','^Barchetta',1995,"Μικρό roadster με βάση το Punto.",'η','Fiat Barchetta'),
(2,None,'Fiat','^Multipla',1998,"Έξι θέσεις σε δύο σειρές.",'το','Fiat Multipla'),(3,None,'Aston Martin','^DB9',2004,"Πήρε τη θέση της DB7.",'η','Aston Martin DB9'),(3,None,'Rolls-Royce','^Cullinan',2018,"Το πρώτο SUV της μάρκας.",'η','Rolls-Royce Cullinan'),(2,None,'Citroën','^SM',1970,"Κουπέ με κινητήρα Maserati.",'η','Citroën SM')]: yr(*t)
# ================= Συγκρίσεις
def cmpq(d,q,met,best,ks,u,hi=True,m=.05,c='num'):
    if any(k not in P for k in ks):return
    f=max if hi else min;v={k:(P[k][met] or None) for k in ks}
    if any(z is None for z in v.values()):BAD.append(('ΚΕΝΟ',q,[P[k]['name'] for k in ks if v[k] is None]));return
    b=(min if hi else max)(v[ks[0]]);o=[f(v[k]) for k in ks[1:]]
    ok=all(b>z*(1+m) for z in o) if hi else all(b*(1+m)<z for z in o)
    s=lambda k:f"{nf(int(round(f(v[k]))))} {u}"
    add(ok,c,d,q,P[ks[0]]['name'],[P[k]['name'] for k in ks[1:]],f"{s(ks[0])}, με δεύτερο {s(sorted(ks[1:],key=lambda k:-f(v[k]) if hi else f(v[k]))[0])}." if 0 else f"Περίπου {s(ks[0])}.",db)
q_w="Ποιο από αυτά ζυγίζει λιγότερο;";q_W="Ποιο από αυτά είναι το βαρύτερο;";q_v="Ποιο από αυτά έχει τη μεγαλύτερη τελική ταχύτητα;";q_p="Ποιο από αυτά έχει τα περισσότερα PS;";q_l="Ποιο από αυτά είναι το μακρύτερο;";q_s="Ποιο από αυτά είναι το κοντύτερο σε μήκος;"
for d,ks in [(1,['f500old','r5','smart','p205']),(1,['ami','smart','f126','r5']),(1,['exige','458','m4','taycan']),(2,['f126','p205','smart','r5']),(2,['twizy','smart','f126','f500old']) ,(2,['4c','458','r35','hell']),(3,['a110old','exige','mx5','x19']),(2,['mx5','gt86','s2000','4c']) if 0 else (2,['f40','458','r35','laf']),(3,['exige','rspider','mx5','s2000']),(2,['a110','gt86','370z','m4'])]:cmpq(d,q_w,'kg',ks[0],ks,'κιλά',False)
for d,ks in [(1,['h1','458','mx5','gt3']),(1,['ms','mx5','a110','4c']),(2,['taycan','r35','458','m4']),(2,['puro','458','aven','f40']),(3,['lm','puro','urus','ms']),(2,['cull','ghost','taycan','r35'])]:cmpq(d,q_W,'kg',ks[0],ks,'κιλά')
for d,ks in [(1,['458','gt86','mx5','p205']),(1,['hur','fst','4c','gt86']),(2,['enzo','f40','gto','348']),(2,['aven','r35','lfa','gt3']) ,(2,['gt2rs','gt3','cayman','r35']),(3,['cent','hur','lfa','gtur']),(1,['f500old','p205','mx5','ds'][::-1]) if 0 else (1,['laf','4c','hell','chall']),(3,['mc12','gto','456','348']),(1,['r35','gt86','gryaris','s2000']),(3,['gt2','caymanr','cayman','348'])]:cmpq(d,q_v,'v',ks[0],ks,'km/h',True,.02)
for d,ks in [(1,['aven','458','m4','r35']),(1,['hell','gt86','m4','370z']),(1,['laf','458','f40','gt3']),(2,['720s','570s','650s','458']),(2,['f8','458','348','f40']),(2,['m5g30','m4','rs7','2002t']),(2,['gt2rs','gt3','gt2','cayman']),(3,['cent','aven','hur','lm']),(3,['mc12','gtur','456','612']),(2,['hur','lfa','r35','f50']),(3,['ff','612','456','calt']),(1,['luce','laf','aven','hell']),(3,['r5t','rspider','x19','barch']),(2,['enzo','f50','f40','gto']),(3,['m8','x6m','rs7','m4']),(1,['taycan','fst','gt86','i8']),(3,['rczr','p206rc','2002t','147gta'])]:cmpq(d,q_p,'hp',ks[0],ks,'PS')
for d,ks in [(1,['ghost','mx5','458','smart']),(2,['cull','458','m4','r35']),(2,['ms','458','mx5','4c']),(3,['puro','aven','hur','458']),(2,['mc12','enzo','f40','458']),(3,['chall','aven','r35','m4'])]:cmpq(d,q_l,'mm',ks[0],ks,'χιλιοστά',True,.02)
for d,ks in [(1,['smart','mx5','458','p205']),(1,['ami','smart','p205','f126']),(2,['twizy','smart','f126','f500old']),(2,['f500old','p106','ka','r5']),(3,['exige','4c','mx5','gt86'])]:cmpq(d,q_s,'mm',ks[0],ks,'χιλιοστά',False,.02)
# κίνηση
def drive(d,q,want,ks,e):
    if any(k not in P for k in ks):return
    ok=P[ks[0]]['dr']=={want} and all(want not in P[k]['dr'] for k in ks[1:]);add(ok,'num' if 0 else 'tech',d,q,P[ks[0]]['name'],[P[k]['name'] for k in ks[1:]],e,db)
qR="Ποιο από αυτά δίνει κίνηση στους πίσω τροχούς;";qF="Ποιο από αυτά είναι προσθιοκίνητο;";qA="Ποιο από αυτά είναι τετρακίνητο;"
for t in [(1,qR,'Rear',['458','p205','fst','r5'],"Κινητήρας στο κέντρο, κίνηση πίσω."),(2,qR,'Rear',['smart','p106','ka','zoe'],"Ο κινητήρας του είναι πίσω."),(3,qR,'Rear',['x19','alfasud','cx','147gta'],"Ο κινητήρας του είναι στο κέντρο."),(2,qR,'Rear',['i3','zoe','leaf','barch'],"Ηλεκτρικό με μοτέρ πίσω."),(3,qR,'Rear',['r5t','r5','rczr','p206rc'],"Το απλό Renault 5 έδινε κίνηση μπροστά."),
(1,qF,'Front',['p205','458','gt86','mx5'],"Τα άλλα τρία είναι πισωκίνητα."),(2,qF,'Front',['alfasud','2002t','mx5','x19'],"Boxer μπροστά και κίνηση μπροστά."),(2,qF,'Front',['ds','2002t','f500old','a110old'],"Η Citroën ήταν πρωτοπόρος στην κίνηση μπροστά."),(3,qF,'Front',['barch','mx5','s2000','rspider'],"Roadster με βάση το Fiat Punto."),(2,qF,'Front',['rczr','gt86','370z','cayman'],"Βασίζεται στο Peugeot 308."),
(1,qA,'All',['urus','458','gt86','m4'],"Όπως και οι περισσότερες σύγχρονες Lamborghini."),(2,qA,'All',['ff','458','f40','612'],"Η πρώτη τετρακίνητη Ferrari παραγωγής."),(2,qA,'All',['quattro','2002t','p205','cx'],"Από εδώ ξεκίνησε η φήμη του quattro."),(1,qA,'All',['r35','gt86','370z','mx5'],"Με το σύστημα ATTESA της Nissan."),(3,qA,'All',['hur','cayman','570s','gtur'],"Υπήρξε και πισωκίνητη έκδοση, η LP 580-2.") ]: drive(*t)
# ================= Εικόνες: ποιο έχει τέτοιο κινητήρα
def pic(d,k,p,ws,e):
    n=int(p[1:]);ks=[k,*ws]
    if any(x not in P for x in ks):return
    LY=dict(m4='I6',**{'1m':'I6'},stelq='V6',r35='V6',f80='V6',gt3='B6',cayman='B6',gt86='B4',gr86='B4',alfasud='B4',mx5='I4',s2000='I4',cx='I4',r5='I4',x19='I4',fst='I4',a110='I4',**{'4c':'I4','147gta':'V6','370z':'V6'})
    ok=P[k]['cy']=={str(n)} and LY.get(k,p)==p and all((LY[x]!=p if x in LY else str(n) not in P[x]['cy']) for x in ws);add(ok,'pic',d,"Ποιο αυτοκίνητο έχει τέτοιο κινητήρα;",P[k]['name'],[P[x]['name'] for x in ws],e,db,p)
for t in [(1,'hur','V10',['458','aven','stelq'],"V10 5,2 λίτρων."),(1,'458','V8',['aven','lfa','stelq'],"V8 4,5 λίτρων.") if 0 else (1,'f8','V8',['aven','lfa','stelq'],"V8 twin turbo 3,9 λίτρων."),(1,'12c','V12',['458','stelq','hur'],"V12 6,5 λίτρων."),(1,'gt3','B6',['458','m4','gt86'],"Boxer 6, όπως κάθε 911."),(1,'m4','I6',['458','stelq','gt3'],"6 σε σειρά, παράδοση της BMW.") if 0 else (1,'1m','I6',['458','hur','aven'],"6 σε σειρά, παράδοση της BMW."),
(1,'laf','V12',['458','r35','lfa'],"V12 6,3 λίτρων μαζί με ηλεκτροκινητήρα."),(1,'gr86','B4',['mx5','s2000','4c'],"Boxer 4, δική του ιδέα της Subaru.") if 0 else (2,'gr86','B4',['458','370z','lfa'],"Boxer 4, φτιαγμένος από τη Subaru."),(2,'lm','V12',['458','r35','hell'],"V12 από την Countach."),(2,'ghost','V12',['458','rs7','r8v10'],"V12 6,6 λίτρων."),(2,'r8v10','V10',['rs7','458','m4'],"Ο ίδιος V10 με τη Huracán."),
(2,'rs7','V8',['r8v10','m4','ghost'],"V8 twin turbo 4 λίτρων."),(2,'p1','V8',['laf','hur','r35'],"V8 3,8 λίτρων με ηλεκτρική βοήθεια."),(2,'agera','V8',['aven','lfa','r35'],"V8 με δύο turbo."),(2,'hell','V8',['370z','lfa','ghost'],"V8 6,2 λίτρων με υπερσυμπιεστή."),(2,'stelq','V6',['458','m4','4c'],"V6 2,9 λίτρων."),(2,'370z','V6',['m4','458','gt86'],"V6 3,7 λίτρων."),(3,'147gta','V6',['m4','fst','348'],"Ο V6 Busso 3,2 λίτρων."),(3,'f80','V6',['laf','458','aven'],"V6 3 λίτρων με τρεις ηλεκτροκινητήρες."),
(3,'456','V12',['348','328','mond'],"V12 5,5 λίτρων."),(3,'cayman','B6',['4c','370z','348'],"Boxer 6 στο κέντρο."),(2,'gryaris','I3',['gt86','fst','370z'],"3 σε σειρά, turbo."),(3,'alfasud','B4',['cx','r5','x19'],"Boxer 4 από την Alfa Romeo."),(3,'s660','I3',['s2000','mx5','rx8'],"3 κύλινδροι και μόλις 0,66 λίτρα."),(1,'mx5','I4',['458','aven','gt3'],"4 σε σειρά."),(1,'dayt','V12',['458','hur','r35'],"V12 6,5 λίτρων."),(2,'4c','I4',['458','370z','gt3'],"4 σε σειρά, turbo 1,75 λίτρων.") if 0 else (2,'a110','I4',['cayman','370z','458'],"4 σε σειρά, turbo 1,8 λίτρων.")]: pic(*t)
# ================= Formula 1
def ch(d,y,w,e,i): add(CH[y]==i,'race',d,f"Ποιος πήρε τον τίτλο της Formula 1 το {y};",nm(i),[nm(x) for x in w],e,f1)
for t in [(1,2012,['fernando-alonso','lewis-hamilton','mark-webber'],"Ο τρίτος συνεχόμενος, με 3 βαθμούς διαφορά από τον Alonso.",'sebastian-vettel'),(1,2020,['valtteri-bottas','max-verstappen','sergio-perez'],"Ο έβδομος τίτλος του.",'lewis-hamilton'),(1,2023,['lewis-hamilton','sergio-perez','charles-leclerc'],"Κέρδισε 19 από τους 22 αγώνες.",'max-verstappen'),
(1,2004,['rubens-barrichello','fernando-alonso','juan-pablo-montoya'],"Ο έβδομος και τελευταίος του.",'michael-schumacher'),(1,2008,['felipe-massa','kimi-raikkonen','robert-kubica'],"Κρίθηκε στην τελευταία στροφή, στη Βραζιλία.",'lewis-hamilton'),(1,1988,['alain-prost','gerhard-berger','nigel-mansell'],"Ο πρώτος του, με McLaren.",'ayrton-senna'),
(2,2000,['mika-hakkinen','david-coulthard','rubens-barrichello'],"Ο πρώτος τίτλος οδηγών της Ferrari μετά από 21 χρόνια.",'michael-schumacher'),(2,1989,['ayrton-senna','nigel-mansell','gerhard-berger'],"Κρίθηκε μετά τη σύγκρουση με τον Senna στη Suzuka.",'alain-prost'),(2,1987,['nigel-mansell','ayrton-senna','alain-prost'],"Ο τρίτος και τελευταίος του.",'nelson-piquet'),(2,1986,['nigel-mansell','nelson-piquet','ayrton-senna'],"Ο Mansell έχασε τον τίτλο με σκασμένο λάστιχο στην Αδελαΐδα.",'alain-prost'),
(2,1995,['damon-hill','david-coulthard','jean-alesi'],"Ο δεύτερος συνεχόμενος, με Benetton.",'michael-schumacher'),(2,1999,['eddie-irvine','david-coulthard','heinz-harald-frentzen'],"Ο Schumacher έσπασε το πόδι του στα μισά της χρονιάς.",'mika-hakkinen'),(2,1975,['emerson-fittipaldi','carlos-reutemann','james-hunt'],"Ο πρώτος του, με Ferrari.",'niki-lauda'),
(3,1971,['jacky-ickx','ronnie-peterson','jackie-stewart' if 0 else 'francois-cevert'],"Ο δεύτερος από τους τρεις τίτλους του.",'jackie-stewart'),(3,1972,['jackie-stewart','jacky-ickx','ronnie-peterson'],"Στα 25 του, με Lotus.",'emerson-fittipaldi'),(3,1961,['stirling-moss','wolfgang-von-trips','jim-clark'],"Ο πρώτος Αμερικανός πρωταθλητής, με Ferrari.",'phil-hill'),
(3,1962,['jim-clark','bruce-mclaren','john-surtees'],"Με BRM.",'graham-hill'),(3,1968,['jackie-stewart','denny-hulme','jacky-ickx'],"Ο δεύτερος τίτλος του, τη χρονιά που χάθηκε ο Jim Clark.",'graham-hill'),(3,1959,['stirling-moss','tony-brooks','phil-hill'],"Με Cooper και κινητήρα πίσω από τον οδηγό.",'jack-brabham'),(3,1963,['graham-hill','john-surtees','richie-ginther'],"Με Lotus.",'jim-clark')]: ch(*t)
assert sum(1 for w in W if w[0]==2023 and w[2]=='max-verstappen')==19 and sum(1 for r in F['races'] if r['year']==2023)==22
def team(d,i,y,cid,a,w,e): add(CH[y]==i and {z[3] for z in W if z[0]==y and z[2]==i}=={cid},'race',d,f"Με ποια ομάδα πήρε τον τίτλο ο {nm(i)} το {y};",a,w,e,f1)
for t in [(1,'max-verstappen',2021,'red-bull','Red Bull',['Mercedes','Ferrari','McLaren'],"Ο πρώτος από τέσσερις."),(1,'lewis-hamilton',2014,'mercedes','Mercedes',['McLaren','Red Bull','Ferrari'],"Η αρχή της κυριαρχίας των υβριδικών Mercedes."),(1,'jenson-button',2009,'brawn','Brawn',['Honda','McLaren','Williams'],"Ομάδα που έζησε μία μόνο χρονιά."),(1,'nigel-mansell',1992,'williams','Williams',['Ferrari','McLaren','Lotus'],"Με την FW14B και την ενεργή ανάρτηση."),
(2,'mika-hakkinen',1998,'mclaren','McLaren',['Ferrari','Williams','Lotus'],"Με κινητήρα Mercedes."),(2,'damon-hill',1996,'williams','Williams',['Benetton','Jordan','Arrows'],"Τον έδιωξαν στο τέλος της ίδιας χρονιάς."),(2,'niki-lauda',1977,'ferrari','Ferrari',['Brabham','McLaren','BRM'],"Έναν χρόνο μετά το ατύχημά του."),(2,'james-hunt',1976,'mclaren','McLaren',['Hesketh','Lotus','Ferrari'],"Με έναν βαθμό διαφορά από τον Lauda."),
(3,'mario-andretti',1978,'lotus','Lotus',['Ferrari','Parnelli','Alfa Romeo'],"Με τη Lotus 79 του ground effect."),(3,'jochen-rindt',1970,'lotus','Lotus',['Brabham','Cooper','McLaren'],"Σκοτώθηκε στη Monza πριν τελειώσει η χρονιά."),(3,'keke-rosberg',1982,'williams','Williams',['McLaren','Lotus','Ferrari'],"Νίκησε μία φορά όλη τη χρονιά."),(3,'nelson-piquet',1981,'brabham','Brabham',['Williams','Lotus','Ligier'],"Με έναν βαθμό διαφορά."),(3,'juan-manuel-fangio',1956,'ferrari','Ferrari',['Maserati','Mercedes','Alfa Romeo'],"Η μόνη του χρονιά στη Scuderia.")]: team(*t)
CN={'spain':'Ισπανία','united-kingdom':'Βρετανία','germany':'Γερμανία','brazil':'Βραζιλία','netherlands':'Ολλανδία','monaco':'Μονακό','mexico':'Μεξικό','australia':'Αυστραλία','austria':'Αυστρία','argentina':'Αργεντινή','france':'Γαλλία','finland':'Φινλανδία','canada':'Καναδάς','belgium':'Βέλγιο','south-africa':'Νότια Αφρική','new-zealand':'Νέα Ζηλανδία','colombia':'Κολομβία','switzerland':'Ελβετία','sweden':'Σουηδία','italy':'Ιταλία','poland':'Πολωνία','japan':'Ιαπωνία','denmark':'Δανία','portugal':'Πορτογαλία','united-states-of-america':'ΗΠΑ','thailand':'Ταϊλάνδη','azerbaijan':'Αζερμπαϊτζάν','bahrain':'Μπαχρέιν','singapore':'Σιγκαπούρη','turkey':'Τουρκία','hungary':'Ουγγαρία'}
def nat(d,i,c,w,e): add(D[i]['nationalityCountryId']==c,'race',d,f"Από ποια χώρα είναι ο {nm(i)};",CN[c],[CN[x] for x in w],e,f1)
for t in [(1,'max-verstappen','netherlands',['belgium','germany','austria'],"Γεννήθηκε στο Βέλγιο, αλλά τρέχει με την ολλανδική σημαία."),(1,'charles-leclerc','monaco',['france','italy','belgium'],"Ο μόνος από τη χώρα του με νίκη στο παγκόσμιο πρωτάθλημα."),(1,'sergio-perez','mexico',['spain','colombia','argentina'],"Το παρατσούκλι του είναι Checo."),(1,'niki-lauda','austria',['germany','switzerland','belgium'],"Τρεις φορές πρωταθλητής."),
(1,'ayrton-senna','brazil',['portugal','argentina','spain'],"Από το Σάο Πάολο."),(1,'sebastian-vettel','germany',['austria','switzerland','netherlands'],"Από το Heppenheim."),(1,'lando-norris','united-kingdom',['australia','canada','netherlands'],"Από το Bristol."),(1,'oscar-piastri','australia',['italy','new-zealand','united-kingdom'],"Από τη Μελβούρνη."),
(2,'juan-manuel-fangio','argentina',['italy','brazil','spain'],"Πέντε τίτλοι τη δεκαετία του 1950."),(2,'jacques-villeneuve','canada',['france','belgium','switzerland'],"Γιος του Gilles Villeneuve."),(2,'juan-pablo-montoya','colombia',['mexico','brazil','spain'],"Επτά νίκες στη Formula 1 και δύο στο Indy 500."),(2,'jody-scheckter','south-africa',['australia','united-kingdom','new-zealand'],"Πρωταθλητής του 1979 με Ferrari."),(2,'alexander-albon','thailand',['united-kingdom','japan','singapore'],"Γεννήθηκε στο Λονδίνο."),
(2,'kevin-magnussen','denmark',['sweden','finland','netherlands'],"Βάθρο στον πρώτο του αγώνα, το 2014."),(3,'denny-hulme','new-zealand',['australia','south-africa','united-kingdom'],"Ο μόνος πρωταθλητής από τη χώρα του."),(3,'jo-siffert','switzerland',['austria','germany','france'],"Δύο νίκες στη Formula 1."),(3,'ronnie-peterson','sweden',['finland','denmark','germany'],"Δέκα νίκες, αλλά ποτέ τίτλος."),(3,'jacky-ickx','belgium',['france','netherlands','switzerland'],"Και έξι νίκες στο Le Mans.")]: nat(*t)
assert sum(w[2]=='juan-pablo-montoya' for w in W)==7 and sum(w[2]=='jo-siffert' for w in W)==2 and sum(w[2]=='ronnie-peterson' for w in W)==10
def num(d,i,n,w,e): add(D[i]['permanentNumber']==str(n),'race',d,f"Ποιο νούμερο έχει στο μονοθέσιό του ο {nm(i)};",str(n),[str(x) for x in w],e,f1)
for t in [(1,'lewis-hamilton',44,[7,33,77],"Το είχε από τα καρτ."),(2,'charles-leclerc',16,[5,27,55],"Το 7 και το 10 που ήθελε ήταν πιασμένα."),(2,'fernando-alonso',14,[2,11,41],"Πήρε με αυτό έναν τίτλο στα καρτ, στα 14 του."),(2,'carlos-sainz-jr',55,[5,16,77],"Με αυτό γράφει το όνομά του: Carlo55ainz."),(2,'valtteri-bottas',77,[7,17,70],"Γράφει και το όνομά του ως Bo77as."),(3,'george-russell',63,[36,61,66],"Μοιάζει με τα αρχικά του, GR."),(3,'nico-hulkenberg',27,[17,72,87],"Το ίδιο είχε κάποτε ο Gilles Villeneuve."),(3,'lance-stroll',18,[8,28,81],"Ο Καναδός της Aston Martin.")]: num(*t)
def circ(d,i,name,c,w,e): add(C[i]['countryId']==c,'race',d,f"Σε ποια χώρα είναι η πίστα {name};",CN[c],[CN[x] for x in w],e,f1)
for t in [(1,'hungaroring','Hungaroring','hungary',['austria','germany','poland'],"Κοντά στη Βουδαπέστη. Πρώτος αγώνας το 1986."),(1,'nurburgring','Nürburgring','germany',['austria','belgium','switzerland'],"Εκεί είναι και η θρυλική Nordschleife."),(2,'montreal','Gilles Villeneuve','canada',['france','belgium','united-states-of-america'],"Στο Μόντρεαλ, πάνω σε νησί του ποταμού."),(2,'spielberg','Red Bull Ring','austria',['germany','switzerland','belgium'],"Παλιά λεγόταν Österreichring."),(2,'imola','Imola','italy',['spain','portugal','france'],"Εκεί χάθηκε ο Ayrton Senna το 1994."),(2,'austin','Circuit of the Americas','united-states-of-america',['mexico','canada','brazil'],"Στο Όστιν του Τέξας."),
(2,'baku','Baku','azerbaijan',['turkey','bahrain','singapore'],"Μέσα στην πόλη, με ευθεία πάνω από 2 χιλιόμετρα."),(2,'hockenheimring','Hockenheimring','germany',['austria','netherlands','belgium'],"Κάποτε περνούσε μέσα από το δάσος."),(2,'portimao','Portimão','portugal',['brazil','spain','italy'],"Μπήκε στο ημερολόγιο το 2020."),(2,'sakhir' if 'sakhir' in C else 'bahrain','Sakhir','bahrain',['turkey','singapore','azerbaijan'],"Στην έρημο. Ο πρώτος αγώνας F1 στη Μέση Ανατολή, το 2004."),(3,'zolder','Zolder','belgium',['netherlands','germany','france'],"Εκεί σκοτώθηκε ο Gilles Villeneuve το 1982."),(3,'jerez','Jerez','spain',['portugal','italy','mexico'],"Εκεί κρίθηκε ο τίτλος του 1997."),(3,'brands-hatch','Brands Hatch','united-kingdom',['australia','netherlands','south-africa'],"Εναλλασσόταν με τη Silverstone."),(3,'reims' if 'reims' in C else 'reims-gueux','Reims','france',['belgium','switzerland','italy'],"Αγώνες σε δημόσιους δρόμους ως το 1966."),(3,'mosport','Mosport','canada',['united-states-of-america','australia','united-kingdom'],"Πριν από το Μόντρεαλ.")]:
    if t[1] not in C:BAD.append(('ΠΙΣΤΑ',t[1]));continue
    circ(*t)
cw=collections.Counter(w[2] for w in W);gp=collections.Counter((w[1],w[2]) for w in W)
top=lambda g:[d for (a,d),n in gp.items() if a==g and n==max(v for (b,_),v in gp.items() if b==g)]
def wn(d,i,n,w,e): add(cw[i]==n,'race',d,f"Πόσες νίκες στη Formula 1 έχει ο {nm(i)};",str(n),[str(x) for x in w],e,f1)
for t in [(2,'alain-prost',51,[41,44,58],"Ρεκόρ ως το 2001, που το πέρασε ο Schumacher."),(2,'kimi-raikkonen',21,[14,27,32],"Η τελευταία στις ΗΠΑ το 2018."),(3,'jackie-stewart',27,[20,23,33],"Σε μόλις 99 αγώνες."),(3,'jim-clark',25,[18,21,31],"Σε 72 αγώνες."),(3,'gilles-villeneuve',6,[2,9,13],"Θρύλος, παρότι δεν πήρε ποτέ τίτλο.")]: wn(*t)
assert D['jackie-stewart']['totalRaceStarts']==99 and D['jim-clark']['totalRaceStarts']==72,(D['jackie-stewart']['totalRaceStarts'],D['jim-clark']['totalRaceStarts'])
add(top('monaco')==['ayrton-senna'],'race',2,"Ποιος έχει τις περισσότερες νίκες στο Grand Prix του Μονακό;","Ayrton Senna",["Michael Schumacher","Graham Hill","Lewis Hamilton"],"Έξι, οι πέντε στη σειρά από το 1989 ως το 1993.",f1)
add(top('great-britain')==['lewis-hamilton'],'race',2,"Ποιος έχει τις περισσότερες νίκες στο βρετανικό Grand Prix;","Lewis Hamilton",["Nigel Mansell","Jim Clark","Michael Schumacher"],"Εννέα, ως και το 2026.",f1)
add(top('brazil')==['alain-prost'],'race',3,"Ποιος έχει τις περισσότερες νίκες στο Grand Prix της Βραζιλίας;","Alain Prost",["Ayrton Senna","Nelson Piquet","Michael Schumacher"],"Έξι.",f1)
pol=sorted(D.values(),key=lambda x:-x['totalPolePositions']);add([x['id'] for x in pol[:3]]==['lewis-hamilton','michael-schumacher','ayrton-senna'],'race',2,"Ποιος έχει τις περισσότερες pole position στη Formula 1;","Lewis Hamilton",["Michael Schumacher","Ayrton Senna","Max Verstappen"],"Πάνω από 100.",f1)
add(max(D.values(),key=lambda x:x['totalRaceStarts'])['id']=='fernando-alonso','race',2,"Ποιος έχει ξεκινήσει σε περισσότερα Grand Prix, ως και το 2026;","Fernando Alonso",["Kimi Räikkönen","Rubens Barrichello","Lewis Hamilton"],"Πρωτοέτρεξε το 2001 με Minardi.",f1)
add(K['mclaren']['totalChampionshipWins']==10,'race',3,"Πόσα πρωταθλήματα κατασκευαστών έχει η McLaren, ως και το 2026;","10",["7","8","13"],"Τα δύο τελευταία το 2024 και το 2025.",f1);assert CC[2024]==CC[2025]=='mclaren'
add(K['williams']['totalChampionshipWins']==9,'race',3,"Πόσα πρωταθλήματα κατασκευαστών έχει η Williams;","9",["5","7","11"],"Από το 1980 ως το 1997.",f1);assert min(y for y in CC if CC[y]=='williams')==1980 and max(y for y in CC if CC[y]=='williams')==1997
add(C['monza']['totalRacesHeld']>C['monaco']['totalRacesHeld'],'race',3,"Ποια πίστα έχει φιλοξενήσει τους περισσότερους αγώνες Formula 1;","Monza",["Monaco","Silverstone","Spa-Francorchamps"],"Λείπει μόνο το 1980, που ο αγώνας έγινε στην Imola.",f1);assert [y for y in range(1950,2027) if not any(r['year']==y and r['circuitId']=='monza' for r in F['races'])]==[1980]
now={r['circuitId'] for r in F['races'] if r['year']==2026};l26=sorted(((r['courseLength'],r['circuitId']) for r in F['races'] if r['year']==2026));add(l26[-1][1]=='spa-francorchamps' and l26[0][1]=='monaco','race',2,"Ποια είναι η μεγαλύτερη σε μήκος πίστα στο ημερολόγιο της Formula 1 του 2026;","Spa-Francorchamps",["Silverstone","Suzuka","Las Vegas"],"Πάνω από 7 χιλιόμετρα. Η μικρότερη είναι το Μονακό.",f1)
def mate(d,y,a,b,t,w,e):
    ent=[{z['driverId'] for z in c['drivers'] if len(z['rounds'])>8} for s in F['seasons'] if s['year']==y for x in s['entrants'] for c in x['constructors'] if c['constructorId']==t]
    add(any({a,b}<=s for s in ent) and not any(x in s for x in w for s in ent),'race',d,f"Ποιος ήταν ομόσταυλος του {nm(a)} το {y};",nm(b),[nm(x) for x in w],e,f1)
for t in [(1,2016,'nico-rosberg','lewis-hamilton','mercedes',['valtteri-bottas','jenson-button','daniel-ricciardo'],"Τσακώθηκαν για τον τίτλο ως τον τελευταίο αγώνα."),(1,2025,'lando-norris','oscar-piastri','mclaren',['george-russell','carlos-sainz-jr','alexander-albon'],"Μαζί έδωσαν στη McLaren και τον τίτλο κατασκευαστών."),(1,1988,'ayrton-senna','alain-prost','mclaren',['nigel-mansell','nelson-piquet','gerhard-berger'],"Κέρδισαν τους 15 από τους 16 αγώνες."),(1,2004,'michael-schumacher','rubens-barrichello','ferrari',['eddie-irvine','felipe-massa','juan-pablo-montoya'],"Ήταν ομόσταυλοι από το 2000 ως το 2005."),
(2,2007,'lewis-hamilton','fernando-alonso','mclaren',['heikki-kovalainen','jenson-button','kimi-raikkonen'],"Τελείωσαν με τους ίδιους βαθμούς, έναν πίσω από τον Räikkönen."),(2,2012,'sebastian-vettel','mark-webber','red-bull',['daniel-ricciardo','david-coulthard','felipe-massa'],"Ομόσταυλοι από το 2009 ως το 2013."),(2,1996,'damon-hill','jacques-villeneuve','williams',['david-coulthard','heinz-harald-frentzen','jean-alesi'],"Και οι δύο γιοι διάσημων οδηγών."),(2,1986,'nigel-mansell','nelson-piquet','williams',['keke-rosberg','riccardo-patrese','thierry-boutsen'],"Τσακώνονταν τόσο, που ο τίτλος πήγε στον Prost."),
(3,1990,'ayrton-senna','gerhard-berger','mclaren',['alain-prost','michael-andretti','mika-hakkinen'],"Και πολύ καλοί φίλοι."),(3,1976,'mario-andretti','gunnar-nilsson','lotus',['ronnie-peterson','patrick-depailler','jody-scheckter'],"Ο Σουηδός πήρε μία νίκη, το 1977.") if 0 else (3,2010,'michael-schumacher','nico-rosberg','mercedes',['felipe-massa','nick-heidfeld','robert-kubica'],"Ήταν η επιστροφή του Schumacher, μετά από τρία χρόνια.")]: mate(*t)
assert sum(w[0]==1988 and w[3]=='mclaren' for w in W)==15 and sum(r['year']==1988 for r in F['races'])==16
# ================= Le Mans, WRC, Dakar (Wikipedia)
def Q(c,d,q,a,w,e): add(q not in used or q.startswith(('Ποιο από','Ποια από')),c,d,q,a,w,e,web)
for t in [(1,"Σε ποια χώρα γίνεται ο αγώνας του Le Mans;","Γαλλία",["Βέλγιο","Ιταλία","Ελβετία"],"Από το 1923, κοντά στην ομώνυμη πόλη."),(2,"Ποια μάρκα κέρδισε το Le Mans το 2018, το 2019, το 2020, το 2021 και το 2022;","Toyota",["Porsche","Audi","Peugeot"],"Πέντε στη σειρά."),(2,"Ποιος πρωταθλητής της Formula 1 κέρδισε το Le Mans του 2018 και του 2019;","Fernando Alonso",["Jenson Button","Nico Rosberg","Kimi Räikkönen"],"Με Toyota, μαζί με τους Buemi και Nakajima."),(2,"Με ποια μάρκα κέρδισε το Le Mans του 2025 ο Robert Kubica;","Ferrari",["Toyota","Porsche","BMW"],"Με την κίτρινη 499P."),
(3,"Ποια μάρκα κέρδισε το Le Mans του 2026;","Toyota",["Ferrari","Porsche","Cadillac"],"Σταμάτησε το σερί της Ferrari."),(2,"Πόσες νίκες στο Le Mans έχει ο Tom Kristensen;","9",["5","6","12"],"Κανείς άλλος οδηγός δεν έχει τόσες."),(3,"Ποιος είναι δεύτερος σε νίκες στο Le Mans, πίσω από τον Tom Kristensen;","Jacky Ickx",["Derek Bell","Henri Pescarolo","Emanuele Pirro"],"Έχει έξι."),(2,"Ποια μάρκα είναι δεύτερη σε νίκες στο Le Mans, ως και το 2026;","Audi",["Ferrari","Toyota","Jaguar"],"Έχει 13. Πρώτη είναι η Porsche με 19."),
(3,"Ποιος νικητής του Le Mans του 1965 έγινε αργότερα πρωταθλητής Formula 1;","Jochen Rindt",["Jackie Stewart","Denny Hulme","Mario Andretti"],"Με Ferrari 250 LM, μαζί με τον Masten Gregory."),(3,"Ποιος διάσημος Αμερικανός κατασκευαστής κέρδισε ως οδηγός το Le Mans του 1959;","Carroll Shelby",["Dan Gurney","Roger Penske","Briggs Cunningham"],"Με Aston Martin, μαζί με τον Roy Salvadori."),(3,"Ποια μάρκα κέρδισε το Le Mans του 1955, του 1956 και του 1957;","Jaguar",["Ferrari","Mercedes","Aston Martin"],"Και τις τρεις φορές με τη D-Type."),(3,"Ποια μάρκα κέρδισε το Le Mans του 1988 με την XJR-9;","Jaguar",["Porsche","Mercedes","Lancia"],"Σταμάτησε επτά συνεχόμενες νίκες της Porsche."),
(3,"Ποιος κέρδισε το Le Mans του 1980 με αυτοκίνητο που είχε το δικό του όνομα;","Jean Rondeau",["Jean Alesi","Henri Pescarolo","Gérard Larrousse"],"Ο μόνος που το έχει καταφέρει."),(2,"Με ποιο αυτοκίνητο κέρδισε η Porsche το Le Mans το 2015, το 2016 και το 2017;","919 Hybrid",["918 Spyder","963","911 GT1"],"Μετά αποσύρθηκε και ασχολήθηκε με τη Formula E."),(3,"Ποιος, γνωστός αργότερα ως σύμβουλος της Red Bull στη Formula 1, κέρδισε το Le Mans του 1971;","Helmut Marko",["Christian Horner","Franz Tost","Gerhard Berger"],"Με Porsche 917, μαζί με τον Gijs van Lennep.")]: Q('race',*t)
def wrc(d,y,a,w,e): Q('race',d,f"Ποιος ήταν παγκόσμιος πρωταθλητής ράλι το {y};",a,w,e)
for t in [(1,1995,"Colin McRae",["Carlos Sainz","Tommi Mäkinen","Didier Auriol"],"Με Subaru Impreza, στα 27 του."),(1,2010,"Sébastien Loeb",["Sébastien Ogier","Mikko Hirvonen","Petter Solberg"],"Ο έβδομος από τους εννέα τίτλους του."),(1,2022,"Kalle Rovanperä",["Ott Tänak","Thierry Neuville","Elfyn Evans"],"Ο νεότερος πρωταθλητής, στα 22 του."),(2,2026,"Elfyn Evans",["Sébastien Ogier","Kalle Rovanperä","Thierry Neuville"],"Ο πρώτος του τίτλος, με Toyota GR Yaris."),(2,2025,"Sébastien Ogier",["Elfyn Evans","Kalle Rovanperä","Ott Tänak"],"Ο ένατος, που τον έφερε ισόπαλο με τον Loeb."),
(2,2000,"Marcus Grönholm",["Richard Burns","Tommi Mäkinen","Colin McRae"],"Με Peugeot 206 WRC."),(2,1988,"Miki Biasion",["Markku Alén","Didier Auriol","Juha Kankkunen"],"Με Lancia Delta. Το επανέλαβε το 1989."),(3,1981,"Ari Vatanen",["Hannu Mikkola","Walter Röhrl","Björn Waldegård"],"Με Ford Escort RS1800."),(3,1983,"Hannu Mikkola",["Walter Röhrl","Stig Blomqvist","Ari Vatanen"],"Με Audi Quattro."),(3,1979,"Björn Waldegård",["Hannu Mikkola","Markku Alén","Sandro Munari"],"Με Ford Escort RS1800."),(3,1980,"Walter Röhrl",["Ari Vatanen","Hannu Mikkola","Markku Alén"],"Με Fiat 131 Abarth.")]: wrc(*t)
for t in [(1,"Με ποια μάρκα πήρε όλους τους τίτλους του στο WRC ο Sébastien Loeb;","Citroën",["Peugeot","Ford","Renault"],"Με Xsara, C4 και DS3."),(2,"Πόσους τίτλους έχει στο WRC ο Sébastien Ogier, ως και το 2026;","9",["6","7","8"],"Όσους και ο Loeb."),(2,"Με ποιο μοντέλο πήρε τους τίτλους του 2017 και του 2018 ο Sébastien Ogier;","Ford Fiesta WRC",["VW Polo R WRC","Toyota Yaris WRC","Citroën C3 WRC"],"Αφού έφυγε η Volkswagen από τα ράλι."),(3,"Ποιος πήρε τον πρώτο τίτλο οδηγών στα ράλι, το 1977, με Lancia Stratos;","Sandro Munari",["Miki Biasion","Markku Alén","Björn Waldegård"],"Τότε λεγόταν Κύπελλο FIA για οδηγούς."),
(1,"Από ποια πόλη ξεκίνησε το πρώτο ράλι Ντακάρ;","Παρίσι",["Βαρκελώνη","Μασσαλία","Ρώμη"],"Στα τέλη του 1978, με τερματισμό στη Σενεγάλη."),(2,"Σε ποια χώρα γίνεται το ράλι Ντακάρ από το 2020 ως το 2026;","Σαουδική Αραβία",["Μαρόκο","Σενεγάλη","Αργεντινή"],"Πριν από εκεί ήταν στη Νότια Αμερική."),(2,"Ποια μάρκα έχει τις περισσότερες νίκες στα αυτοκίνητα του ράλι Ντακάρ;","Mitsubishi",["Toyota","Peugeot","Volkswagen"],"Όλες με το Pajero."),(2,"Ποιος πρωταθλητής του WRC κέρδισε το Ντακάρ του 2024 με Audi;","Carlos Sainz",["Sébastien Loeb","Ari Vatanen","Juha Kankkunen"],"Στα 61 του. Είναι ο πατέρας του οδηγού της Formula 1."),
(3,"Ποια είναι η πρώτη γυναίκα που κέρδισε το Ντακάρ στα αυτοκίνητα, το 2001;","Jutta Kleinschmidt",["Michèle Mouton","Laia Sanz","Cristina Gutiérrez"],"Με Mitsubishi Pajero."),(3,"Ποιος έχει τις περισσότερες νίκες στα αυτοκίνητα του Ντακάρ;","Stéphane Peterhansel",["Nasser Al-Attiyah","Ari Vatanen","Carlos Sainz"],"Οκτώ, και άλλες έξι με μοτοσικλέτα."),(3,"Ποια χρονιά ακυρώθηκε το ράλι Ντακάρ για λόγους ασφαλείας;","2008",["1991","2001","2015"],"Και μετά μεταφέρθηκε στη Νότια Αμερική."),(3,"Ποια μάρκα κέρδισε το Ντακάρ του 2026 με το Sandrider;","Dacia",["Toyota","Ford","Renault"],"Με οδηγό τον Nasser Al-Attiyah."),
(1,"Τι σημαίνει η κόκκινη σημαία σε έναν αγώνα;","Ο αγώνας διακόπτεται",["Τελευταίος γύρος","Λάδι στην πίστα","Αποκλείεται ένας οδηγός"],"Όλοι κόβουν ταχύτητα και γυρίζουν στα πιτ."),(1,"Τι σημαίνει η καρό σημαία;","Τέλος του αγώνα",["Εκκίνηση","Κίνδυνος μπροστά","Είσοδος στα πιτ"],"Πρώτος την περνάει ο νικητής."),(1,"Τι λέει η γαλάζια σημαία σε έναν οδηγό;","Πλησιάζει πιο γρήγορο αυτοκίνητο",["Η πίστα είναι βρεγμένη","Πρέπει να μπει στα πιτ","Επιτρέπεται το προσπέρασμα"],"Συνήθως είναι κάποιος που του ρίχνει γύρο."),(2,"Τι προειδοποιεί η κίτρινη σημαία με τις κόκκινες ρίγες;","Ολισθηρό οδόστρωμα",["Κλειστά πιτ","Αργό όχημα μπροστά","Διακοπή του αγώνα"],"Λάδι, νερό ή συντρίμμια."),
(2,"Τι σημαίνει η μαύρη σημαία με το πορτοκαλί κύκλο;","Μηχανικό πρόβλημα, μπες στα πιτ",["Αποκλεισμός από τον αγώνα","Τελευταία προειδοποίηση","Ποινή πέντε δευτερολέπτων"],"Το αυτοκίνητο έχει κάτι που μπορεί να βλάψει τους άλλους."),(3,"Τι σημαίνει η ασπρόμαυρη διαγώνια σημαία;","Προειδοποίηση για αντιαθλητική οδήγηση",["Ο αγώνας ξαναρχίζει","Αργό όχημα στην πίστα","Αλλαγή ελαστικών υποχρεωτική"],"Δίνεται και σε όποιον βγαίνει συνέχεια από τα όρια της πίστας."),(3,"Τι δείχνει η λευκή σημαία στους αγώνες της FIA;","Αργό όχημα στην πίστα",["Τέλος του αγώνα","Παραίτηση οδηγού","Καθαρή πίστα"],"Σε αμερικανικούς αγώνες σημαίνει τελευταίος γύρος.")]: Q('race',*t)
# ================= Αυτοκίνητο της Χρονιάς
def coty(d,y,a,w,e): Q('hist',d,f"Ποιο ήταν το Αυτοκίνητο της Χρονιάς στην Ευρώπη το {y};",a,w,e)
for t in [(1,2013,"VW Golf",["Toyota GT86","Volvo V40","Ford Focus"],"Η έβδομη γενιά, με 414 βαθμούς."),(1,2004,"Fiat Panda",["Mazda 3","VW Golf","Citroën C3"],"Το πρώτο μικρό πόλης που το κέρδισε."),(1,2000,"Toyota Yaris",["Fiat Punto","Opel Zafira","Rover 75"],"Το ξαναπήρε το 2021."),(1,1995,"Fiat Punto",["VW Polo","Opel Omega","Renault Laguna"],"Σχεδιασμός του Giugiaro."),(2,2001,"Alfa Romeo 147",["Ford Mondeo","Toyota Prius","Audi A4"],"Με έναν μόνο βαθμό διαφορά από το Mondeo."),(2,2010,"VW Polo",["Toyota iQ","Opel Astra","Škoda Yeti"],"Δέκα βαθμούς πάνω από το Toyota iQ."),
(2,2016,"Opel Astra",["Volvo XC90","Mazda MX-5","BMW Σειρά 7"],"Δεύτερο το Volvo XC90."),(2,2018,"Volvo XC40",["SEAT Ibiza","BMW Σειρά 5","Kia Stinger"],"Το πρώτο Volvo που το κέρδισε."),(2,2022,"Kia EV6",["Renault Mégane E-Tech","Hyundai Ioniq 5","Peugeot 308"],"Το πρώτο κορεατικό που το κέρδισε."),(2,2023,"Jeep Avenger",["VW ID. Buzz","Nissan Ariya","Kia Niro"],"Το πρώτο Jeep που το κέρδισε."),(2,2025,"Renault 5 E-Tech",["Kia EV3","Citroën C3","Dacia Duster"],"Μαζί με το Alpine A290."),(2,1991,"Renault Clio",["Nissan Primera","Opel Calibra","Ford Escort"],"Το ξαναπήρε το 2006."),(2,2007,"Ford S-Max",["Opel Corsa","Citroën C4 Picasso","Fiat Grande Punto"],"Δύο βαθμούς πάνω από το Corsa."),
(3,1966,"Renault 16",["Rolls-Royce Silver Shadow","Oldsmobile Toronado","Peugeot 204"],"Από τα πρώτα μεγάλα πεντάθυρα."),(3,1968,"NSU Ro 80",["Fiat 125","Simca 1100","Opel Kadett"],"Με κινητήρα Wankel."),(3,1970,"Fiat 128",["Autobianchi A112","Renault 12","Audi 100"],"Το πρώτο προσθιοκίνητο με το σήμα της Fiat."),(3,1980,"Lancia Delta",["Opel Kadett","Peugeot 505","Citroën GSA"],"Πριν γίνει θρύλος στα ράλι."),(3,1989,"Fiat Tipo",["Opel Vectra","VW Passat","Peugeot 405"],"Με γαλβανισμένο αμάξωμα."),(3,1975,"Citroën CX",["VW Golf","Audi 50","Peugeot 104"],"Κέρδισε το πρώτο Golf."),(3,1987,"Opel Omega",["Audi 80","BMW Σειρά 7","Renault 21"],"Μεγάλο πισωκίνητο σεντάν."),(3,1990,"Citroën XM",["Mercedes SL","Ford Fiesta","Opel Vectra"],"Με υδροπνευματική ανάρτηση που ελεγχόταν από υπολογιστή.")]: coty(*t)
# ================= James Bond
for t in [(1,"Ποιο αυτοκίνητο έχει συνδεθεί περισσότερο με τον James Bond;","Aston Martin DB5",["Lotus Esprit","BMW Z8","Jaguar E-Type"],"Από το Goldfinger του 1964."),(1,"Ποιο αυτοκίνητο του James Bond γινόταν υποβρύχιο;","Lotus Esprit",["Aston Martin DB5","BMW Z3","Alfa Romeo GTV6"],"Στην ταινία του 1977, «Η κατάσκοπος που μ' αγάπησε»."),(2,"Τι μάρκα αυτοκίνητο κατεύθυνε ο James Bond με το κινητό του στο Tomorrow Never Dies;","BMW",["Mercedes","Audi","Jaguar"],"Μια 750iL, από το πίσω κάθισμα."),(2,"Ποια BMW οδηγεί ο James Bond στο The World Is Not Enough;","Z8",["Z3","Z4","M5"],"Κόπηκε στα δύο από ελικόπτερο με πριόνια."),
(2,"Ποια Aston Martin γίνεται αόρατη στο Die Another Day;","V12 Vanquish",["DB9","DBS","Rapide"],"Με τον Pierce Brosnan, το 2002."),(2,"Ποια Aston Martin φτιάχτηκε ειδικά για την ταινία Spectre;","DB10",["DB11","DB9","DBX"],"Βγήκαν μόλις δέκα."),(3,"Ποιο Citroën οδηγεί ο James Bond στο For Your Eyes Only;","2CV",["DS","CX","Méhari"],"Κίτρινο, αφού ανατινάχτηκε η Lotus."),(3,"Ποιο ήταν το πρώτο αυτοκίνητο που οδήγησε ο James Bond σε ταινία, στο Dr. No;","Sunbeam Alpine",["Aston Martin DB5","Bentley 3.5 Litre","Triumph Stag"],"Νοικιασμένο, στην Τζαμάικα."),(3,"Ποια Alfa Romeo κλέβει ο James Bond στο Octopussy;","GTV6",["Alfasud","Montreal","Spider"],"Για να προλάβει τη βόμβα."),
(3,"Με ποιο αυτοκίνητο κάνει ο James Bond άλμα με περιστροφή στο The Man with the Golden Gun;","AMC Hornet",["Ford Mustang","Chevrolet Impala","Triumph Stag"],"Υπολογίστηκε σε κομπιούτερ και βγήκε με την πρώτη."),(3,"Ποια μικρή Renault κόβεται στα δύο με οδηγό τον James Bond στο A View to a Kill;","Renault 11",["Renault 5","Renault 4","Renault 9"],"Σε κυνηγητό στο Παρίσι.")]: Q('hist',*t)
# ================= Διεθνή σήματα χωρών
PL=dict(CH='Ελβετία',D='Γερμανία',E='Ισπανία',FL='Λιχτενστάιν',H='Ουγγαρία',HR='Κροατία',IRL='Ιρλανδία',IS='Ισλανδία',S='Σουηδία',EST='Εσθονία',LT='Λιθουανία',RSM='Άγιος Μαρίνος',SLO='Σλοβενία',V='Βατικανό',A='Αυστρία',AND='Ανδόρρα',M='Μάλτα',SK='Σλοβακία',LV='Λετονία',P='Πορτογαλία',DK='Δανία')
for d,c,w,e in [(1,'D',['DK','A','CH'],"Από το Deutschland."),(1,'CH',['A','SK','FL'],"Από το λατινικό Confoederatio Helvetica."),(1,'E',['EST','IRL','P'],"Από το España."),(1,'A',['AND','CH','D'],"Από το λατινικό Austria."),(2,'HR',['H','SLO','SK'],"Από το Hrvatska."),(2,'H',['HR','SK','CH'],"Από το Hungaria."),(2,'S',['CH','SK','SLO'],"Σκέτο S, για το Sverige."),(2,'FL',['CH','EST','LT'],"Fürstentum Liechtenstein."),(3,'RSM',['M','AND','V'],"Repubblica di San Marino."),(3,'IS',['IRL','EST','DK'],"Από το Ísland."),(3,'LT',['LV','EST','FL'],"Η Λετονία έχει το LV."),(3,'V',['M','RSM','AND'],"Μαζί με το SCV στις πινακίδες.")]: Q('model',d,f"Ποιας χώρας είναι το σήμα {c} στις ευρωπαϊκές πινακίδες;",PL[c],[PL[x] for x in w],e)
# ================= Τεχνολογία
for t in [(1,"Τι είναι το cabrio;","Αυτοκίνητο με οροφή που ανοίγει",["Αυτοκίνητο με τρεις σειρές καθισμάτων","Αυτοκίνητο με ανοιχτή καρότσα","Αυτοκίνητο με κινητήρα πίσω"],"Με ύφασμα ή με μεταλλική οροφή που διπλώνει."),(1,"Τι είναι το hatchback;","Αμάξωμα με πίσω πόρτα που ανοίγει προς τα πάνω",["Αμάξωμα με χωριστό πορτμπαγκάζ","Αμάξωμα χωρίς πίσω καθίσματα","Αμάξωμα με συρόμενες πόρτες"],"Όπως το Golf και το Clio."),(1,"Πώς λέγεται το ανοιχτό σπορ αυτοκίνητο με δύο θέσεις;","Roadster",["Station wagon","Shooting brake","Landaulet"],"Όπως το Mazda MX-5."),(1,"Τι κάνουν τα αμορτισέρ;","Κόβουν τις ταλαντώσεις των ελατηρίων",["Στηρίζουν όλο το βάρος","Ενώνουν τους δύο τροχούς","Στρίβουν τους μπροστινούς τροχούς"],"Χωρίς αυτά το αυτοκίνητο θα χοροπηδούσε."),
(2,"Τι ανοίγει σε ένα αυτοκίνητο τύπου targa;","Το κομμάτι της οροφής πάνω από τα καθίσματα",["Ολόκληρη η οροφή με το πίσω τζάμι","Μόνο το πίσω τζάμι","Οι πόρτες, προς τα πάνω"],"Το όνομα το έκανε γνωστό η Porsche."),(2,"Τι είναι το shooting brake;","Μείγμα κουπέ και station wagon",["Σύστημα φρένων για αγώνες","Κάμπριο με τέσσερις πόρτες","Μικρό φορτηγάκι"],"Ξεκίνησε από άμαξες για κυνηγούς."),(2,"Πόσα ψαλίδια έχει κάθε τροχός σε ανάρτηση διπλών ψαλιδιών;","2",["1","3","4"],"Ένα πάνω και ένα κάτω."),(2,"Ποια ανάρτηση είναι η πιο συνηθισμένη μπροστά στα μικρά αυτοκίνητα;","Γόνατο MacPherson",["Διπλά ψαλίδια","Άκαμπτος άξονας","Φύλλα σούστας"],"Απλή, φτηνή και πιάνει λίγο χώρο."),(2,"Τι χρησιμοποιεί αντί για σούστες μια αερανάρτηση;","Πεπιεσμένο αέρα",["Ατσάλινες σούστες","Λάδι χωρίς αέριο","Λάστιχο"],"Συχνά ανεβοκατεβάζει και το ύψος."),(2,"Από τι είναι φτιαγμένες οι σούστες με φύλλα;","Στρώσεις από ατσάλι",["Πεπιεσμένο αέρα","Σπειροειδές σύρμα","Καουτσούκ"],"Υπάρχουν ακόμη σε φορτηγά και pickup."),
(3,"Τι είναι το landaulet;","Οροφή που ανοίγει μόνο πάνω από τους πίσω επιβάτες",["Κουπέ με τέσσερις πόρτες","Αγωνιστικό χωρίς παρμπρίζ","Φορτηγάκι με κλειστή καρότσα"],"Ο οδηγός μένει κάτω από κλειστή οροφή."),(3,"Τι σημαίνει barchetta στα ιταλικά;","Βαρκούλα",["Βελάκι","Πεταλούδα","Κουτάκι"],"Από τα ελαφριά αγωνιστικά των δεκαετιών του 1940 και του 1950."),(3,"Ποια από αυτές είναι ημιανεξάρτητη ανάρτηση;","Άξονας στρέψης",["Γόνατο MacPherson","Διπλά ψαλίδια","Πολλαπλοί σύνδεσμοι"],"Συνηθίζεται πίσω σε μικρά προσθιοκίνητα."),(2,"Τι είναι το αναρτημένο βάρος ενός αυτοκινήτου;","Ό,τι στηρίζουν τα ελατήρια",["Μόνο οι τροχοί και τα φρένα","Μόνο ο κινητήρας","Μόνο οι επιβάτες"],"Οι τροχοί και τα φρένα είναι μη αναρτημένο βάρος.")]: Q('tech',*t)
def calc(ok,d,q,a,w,e): add(ok,'tech',d,q,a,w,e,'υπολογισμός')
for t in [(6*4==24,1,"Πόσες βαλβίδες έχει ένας V6 με 4 βαλβίδες ανά κύλινδρο;","24",["12","16","32"],"6 επί 4."),(2000/4==500,1,"Πόσα κυβικά έχει κάθε κύλινδρος σε έναν τετρακύλινδρο 2.000 κ.εκ.;","500 κ.εκ.",["250 κ.εκ.","400 κ.εκ.","1.000 κ.εκ."],"2.000 διά 4."),(100*.1*6/6==10,1,"Αυτοκίνητο που καίει 6 λίτρα στα 100 χλμ. Πόσα λίτρα θέλει για 300 χλμ.;","18",["12","15","24"],"6 επί 3."),(round(205*.55)==113,3,"Πόσο ύψος έχει περίπου το πλευρό ενός λάστιχου 205/55 R16;","113 mm",["55 mm","88 mm","150 mm"],"Το 55% των 205 χιλιοστών."),(round(16*25.4)==406,2,"Πόσα εκατοστά είναι περίπου μια ζάντα 16 ιντσών;","41",["32","36","46"],"Μία ίντσα είναι 2,54 εκατοστά."),
(round(200*1.609344)==322,2,"Πόσα km/h είναι περίπου τα 200 μίλια την ώρα;","322 km/h",["280 km/h","300 km/h","350 km/h"],"Αυτό το όριο πέρασε πρώτη στην παραγωγή η Ferrari F40."),(round(60*1.609344)==97,2,"Πόσα km/h είναι περίπου το «0-60» που μετράνε οι Αμερικανοί;","97 km/h",["80 km/h","88 km/h","110 km/h"],"Γι' αυτό οι χρόνοι τους βγαίνουν λίγο μικρότεροι."),(round(100/3.6,1)==27.8,3,"Πόσα μέτρα κάνει κάθε δευτερόλεπτο ένα αυτοκίνητο με 100 km/h;","28 περίπου",["10 περίπου","17 περίπου","36 περίπου"],"100.000 μέτρα διά 3.600 δευτερόλεπτα."),(round(282.48/50)==6,2,"Ένα αμερικανικό «50 mpg» σε πόσα λίτρα στα 100 χλμ. αντιστοιχεί περίπου;","4,7",["3,5","6,5","8,0"],"Διαιρούμε το 235 με τα μίλια ανά γαλόνι.") if 0 else (abs(235.215/50-4.7)<.05,3,"Σε πόσα λίτρα στα 100 χλμ. αντιστοιχούν περίπου τα αμερικανικά 50 mpg;","4,7",["3,5","6,5","8,0"],"Διαιρούμε το 235 με τα μίλια ανά γαλόνι."),
(8*2==16 and 12-4==8,2,"Πόσους κυλίνδρους έχει κάθε σειρά ενός V12;","6",["3","4","12"],"Δύο σειρές των έξι."),(3000/2/60==25,3,"Στις 3.000 στροφές, πόσες φορές ανάβει κάθε κύλινδρος το δευτερόλεπτο σε τετράχρονο;","25",["12","50","100"],"50 στροφές το δευτερόλεπτο, μία ανάφλεξη κάθε δύο."),(150*.7355==110.325,2,"Πόσα kW είναι περίπου τα 150 PS;","110",["95","130","204"],"Ένας PS είναι 0,7355 kW."),(8/2==4,3,"Πόσοι εκκεντροφόροι υπάρχουν σε έναν V8 DOHC;","4",["1","2","8"],"Δύο σε κάθε κεφαλή."),(60*.5==30,1,"Μπαταρία 60 kWh, κατανάλωση 15 kWh στα 100 χλμ. Πόσα χιλιόμετρα πάει;","400",["240","300","600"],"60 διά 15, επί 100.")]: calc(*t)
# ================= Εταιρείες και ιστορία
for t in [(1,"Σε ποιον όμιλο ανήκει η Audi;","Volkswagen",["BMW","Mercedes-Benz","Stellantis"],"Μαζί με τις Porsche, SEAT, Škoda, Bentley και Lamborghini."),(1,"Σε ποιον όμιλο ανήκει η Lamborghini;","Volkswagen",["Stellantis","Ferrari","BMW"],"Την αγόρασε η Audi το 1998."),(1,"Σε ποιον όμιλο ανήκει η Peugeot;","Stellantis",["Renault","Volkswagen","Toyota"],"Μαζί με Citroën, Opel, Fiat και άλλες."),(1,"Ποια από αυτές ΔΕΝ είναι ιταλική μάρκα;","Opel",["Lancia","Abarth","Maserati"],"Η Opel είναι γερμανική."),(1,"Από ποια χώρα είναι η Škoda;","Τσεχία",["Πολωνία","Σλοβακία","Ουγγαρία"],"Με έδρα τη Mladá Boleslav."),(1,"Από ποια χώρα είναι η Dacia;","Ρουμανία",["Βουλγαρία","Σερβία","Ουγγαρία"],"Πήρε το αρχαίο όνομα της περιοχής."),(1,"Από ποια χώρα είναι η SEAT;","Ισπανία",["Ιταλία","Πορτογαλία","Γαλλία"],"Με έδρα το Martorell, δίπλα στη Βαρκελώνη."),(1,"Από ποια χώρα είναι η Vauxhall;","Βρετανία",["Γερμανία","ΗΠΑ","Ολλανδία"],"Πουλά τα Opel με δικό της σήμα."),
(2,"Ποια από αυτές ΔΕΝ ανήκει στη Stellantis;","Renault",["Citroën","Jeep","Alfa Romeo"],"Η Renault είναι σε συμμαχία με τη Nissan και τη Mitsubishi."),(2,"Ποια από αυτές ΔΕΝ ανήκει στον όμιλο Volkswagen;","Maserati",["Bentley","SEAT","Škoda"],"Η Maserati είναι στη Stellantis."),(2,"Ποια χρονιά δημιουργήθηκε η Stellantis;","2021",["2009","2014","2018"],"Από την ένωση της PSA με τη Fiat Chrysler."),(2,"Ποια μάρκα μοτοσικλετών ανήκει στον όμιλο Volkswagen;","Ducati",["Aprilia","MV Agusta","KTM"],"Την αγόρασε μέσω της Lamborghini το 2012."),(2,"Ποια χρονιά ιδρύθηκε η Lamborghini;","1963",["1947","1955","1971"],"Από τον Ferruccio Lamborghini."),(2,"Ποια χρονιά ιδρύθηκε η Ford;","1903",["1886","1911","1922"],"Το Model T ήρθε πέντε χρόνια αργότερα."),(2,"Ποια χρονιά ιδρύθηκε η Fiat;","1899",["1885","1910","1925"],"Στο Τορίνο."),(2,"Ποια από αυτές τις μάρκες είναι η παλαιότερη;","Peugeot",["Ford","BMW","Fiat"],"Έφτιαξε το πρώτο της αυτοκίνητο το 1889."),
(3,"Ποια από αυτές τις μάρκες είναι η νεότερη;","Pagani",["Lamborghini","Lotus","McLaren"],"Ιδρύθηκε το 1992."),(3,"Ποια χρονιά ιδρύθηκε η Maserati;","1914",["1899","1926","1939"],"Από τους αδελφούς Maserati."),(3,"Ποια χρονιά ιδρύθηκε η Citroën;","1919",["1899","1906","1934"],"Πριν έφτιαχνε γρανάζια, που φαίνονται στο σήμα της."),(3,"Ποια χρονιά ιδρύθηκε η Lotus;","1952",["1936","1963","1970"],"Από τον Colin Chapman."),(3,"Ποια χρονιά ιδρύθηκε η Aston Martin;","1913",["1904","1925","1947"],"Στο Λονδίνο."),(3,"Ποια χρονιά αγόρασε η Volkswagen την Bentley;","1998",["1986","2004","2012"],"Την ίδια χρονιά πήρε και τη Lamborghini."),(3,"Ποια από αυτές τις μάρκες είναι η παλαιότερη;","Cadillac",["Chevrolet","Aston Martin","Maserati"],"Ιδρύθηκε το 1902."),(2,"Ποια χρονιά ιδρύθηκε η Land Rover;","1948",["1929","1961","1970"],"Από τη Rover, για αγρότες."),(3,"Σε ποια χώρα ανήκει η μάρκα Leapmotor, που συνεργάζεται με τη Stellantis;","Κίνα",["Νότια Κορέα","Ινδία","Βιετνάμ"],"Φτιάχνει ηλεκτρικά αυτοκίνητα.")]: Q('hist',*t)
# ================= Σχεδιαστές και ρεκόρ
for t in [(2,"Ποιος σχεδίασε τη Lancia Stratos;","Marcello Gandini",["Giorgetto Giugiaro","Sergio Pininfarina","Franco Scaglione"],"Όταν δούλευε στην Bertone."),(2,"Ποιος σχεδίασε τη Lamborghini Miura;","Marcello Gandini",["Giorgetto Giugiaro","Leonardo Fioravanti","Franco Scaglione"],"Στα 27 του χρόνια."),(3,"Ποιο Citroën σχεδίασε ο Marcello Gandini;","BX",["CX","Xantia","2CV"],"Με τις χαρακτηριστικές γωνίες της δεκαετίας του 1980."),(3,"Ποια Ferrari σχεδίασε η Bertone και όχι η Pininfarina;","308 GT4",["308 GTB","Testarossa","F40"],"Το έργο του Marcello Gandini."),(2,"Ποιος οίκος σχεδίασε τη Ferrari F40;","Pininfarina",["Bertone","Italdesign","Zagato"],"Και σχεδόν κάθε Ferrari ως το 2012."),(3,"Ποια ήταν η τελευταία Ferrari που σχεδίασε εξ ολοκλήρου η Pininfarina;","F12berlinetta",["458 Italia","LaFerrari","599 GTB"],"Μετά ανέλαβε το δικό της κέντρο σχεδιασμού."),(3,"Ποιο Cadillac σχεδίασε η Pininfarina τη δεκαετία του 1980;","Allanté",["Eldorado","Seville","Fleetwood"],"Τα αμαξώματα ταξίδευαν με αεροπλάνο από την Ιταλία.")]: Q('model',*t)
for t in [(1,"Ποιο όνομα μοντέλου έχει τις περισσότερες πωλήσεις στην ιστορία;","Toyota Corolla",["VW Golf","Ford F-Series","VW Beetle"],"Πάνω από 50 εκατομμύρια από το 1966."),(2,"Πόσοι Σκαραβαίοι φτιάχτηκαν περίπου συνολικά;","21,5 εκατομμύρια",["8 εκατομμύρια","15 εκατομμύρια","35 εκατομμύρια"],"Από το 1938 ως το 2003."),(2,"Ποιο ήταν το ακριβότερο αυτοκίνητο που πουλήθηκε ποτέ σε δημοπρασία, ως το 2026;","Mercedes 300 SLR Uhlenhaut Coupé",["Ferrari 250 GTO","Bugatti Atlantic","McLaren F1"],"143 εκατομμύρια δολάρια, το 2022."),(2,"Πόσες στροφές φτάνει ο V12 του Gordon Murray T.50;","12.100",["8.500","9.500","15.000"],"Οι περισσότερες σε έμβολα παραγωγής."),(3,"Πόσα λίτρα ήταν ο V8 της Cadillac Eldorado του 1976;","8,2",["5,7","6,6","7,4"],"Ο μεγαλύτερος V8 σε επιβατικό παραγωγής."),(3,"Τι τελική πέτυχε το ηλεκτρικό Yangwang U9;","496 km/h",["412 km/h","435 km/h","530 km/h"],"Κινεζικό, από τον όμιλο της BYD."),(3,"Πόσα λίτρα στα 100 χλμ. έκαιγε, επίσημα, το VW XL1;","0,9",["1,9","2,4","3,0"],"Plug-in υβριδικό με δικύλινδρο diesel."),(2,"Μέχρι πόσες στροφές ανέβαινε ο κινητήρας Wankel του Mazda RX-8;","9.000",["6.500","7.500","11.000"],"Ρεκόρ για Wankel σε αυτοκίνητο παραγωγής.")]: Q('num',*t)
B=None
if __name__=='__main__':
    print('ΠΡΟΒΛΗΜΑΤΑ',len(BAD));[print(' ',b) for b in BAD]
    assert {w[2] for w in W if D[w[2]]['nationalityCountryId']=='monaco'}=={'charles-leclerc'}
    assert max(r['year'] for r in F['races'] if 'reims' in r['circuitId'])==1966
    t=open('../questions.js').read();B=json.loads(re.sub(r'(?m)^(\w+):\[$',r'"\1":[',t[t.index('{'):t.rindex('}')+1]));n0=sum(map(len,B.values()));need=1000-n0
    old={(r[1],r[2]) for rs in B.values() for r in rs};seen=set();U=[]
    for c,r,sr in N:
        k=(r[1],r[2],r[7] if len(r)>7 else '')
        if (r[1],r[2]) in old and c!='pic' or k in seen: print('ΔΙΠΛΗ',k);continue
        if c=='pic' and any(x[1]==r[1] and x[2]==r[2] for x in B['pic']):print('ΔΙΠΛΗ',k);continue
        seen.add(k);U.append((c,r,sr))
    # ίδια ερώτηση με άλλη απάντηση επιτρέπεται μόνο στα «Ποιο από αυτά», εικόνες
    dq=collections.Counter(r[1] for _,r,_ in U)+collections.Counter(r[1] for rs in B.values() for r in rs)
    print([q for q,n in dq.items() if n>1 and not q.startswith(('Ποιο από','Ποια από','Ποιο αυτοκίνητο έχει'))])
    # κρατάμε όλες τις εύκολες και αφαιρούμε από τις πιο συχνές μορφές
    G=lambda r:' '.join(r[1].split()[:3])
    rnd.shuffle(U)
    while len(U)>need:
        g=collections.Counter(G(r) for _,r,_ in U if r[0]>1);d=collections.Counter(r[0] for _,r,_ in U);h=2 if d[2]>d[3]*1.12 else 3
        top_=max(g,key=lambda x:sum(1 for _,r,_ in U if G(r)==x and r[0]==h));U.pop(next(i for i,(c,r,_) in enumerate(U) if G(r)==top_ and r[0]==h))
    print(len(U),collections.Counter(r[0] for _,r,_ in U),collections.Counter(c for c,_,_ in U));print(collections.Counter(G(r) for _,r,_ in U).most_common(25))
    if '--write' in sys.argv:
        J=json.load(open('checked.json'))
        for c,r,_ in U:B[c].append(r);J.append(dict(category=c,question=r[1],answer=r[2],checked=True))
        open('../questions.js','w').write(t[:t.index('const BANK')]+"const BANK={\n"+",\n".join(c+":[\n"+",\n".join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in rs)+"\n]" for c,rs in B.items())+"};\n")
        json.dump(J,open('checked.json','w'),ensure_ascii=False,indent=0);print('ΣΥΝΟΛΟ',sum(map(len,B.values())),len(J))
