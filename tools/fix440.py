# Διορθώσεις μετά την ανάγνωση των 440 (τρέχει από τον φάκελο tools)
import json,re
t=open('../questions.js').read();B=json.loads(re.sub(r'(?m)^(\w+):\[$',r'"\1":[',t[t.index('{'):t.rindex('}')+1]));J=json.load(open('checked.json'))
def swap(c,q,new):
    r=[x for x in B[c] if x[1]==q];assert len(r)==1,(q,len(r));o=r[0][2];B[c][B[c].index(r[0])]=new
    j=[x for x in J if x['question']==q and x['answer']==o];assert len(j)==1;j[0].update(question=new[1],answer=new[2])
swap('hist',"Ποια χρονιά ξεκίνησε η παραγωγή της BMW Z3;",[2,"Ποια χρονιά ιδρύθηκε η Chevrolet;","1911","1898","1925","1933","Από τον οδηγό αγώνων Louis Chevrolet και τον William Durant."])
swap('hist',"Ποια χρονιά ξεκίνησε η παραγωγή του Audi R8;",[2,"Ποια χρονιά ιδρύθηκε η Toyota;","1937","1919","1948","1958","Ξεκίνησε μέσα από την εταιρεία αργαλειών Toyoda."])
swap('hist',"Ποια χρονιά ξεκίνησε η παραγωγή του VW Corrado;",[3,"Ποια χρονιά ιδρύθηκε η Mazda;","1920","1935","1949","1960","Στη Χιροσίμα, αρχικά για προϊόντα φελλού."])
E={"Πόσους κυλίνδρους έχει το Dodge Challenger SRT Hellcat;":"V8 6,2 λίτρων με υπερσυμπιεστή.","Πόσους κυλίνδρους έχει η κλασική Alpine A110;":"Πίσω από τον άξονα, με μηχανικά μέρη Renault.","Πόσους κυλίνδρους έχει η Aston Martin Vulcan;":"7,0 λίτρα, μόνο για πίστα.",
"Πόσους κυλίνδρους έχει η Chevrolet Corvette Z06 του 2014;":"6,2 λίτρα με υπερσυμπιεστή.","Πόσους κυλίνδρους έχει η Ferrari F8 Tributo;":"3,9 λίτρα και 720 PS.","Πόσους κυλίνδρους έχει η Ferrari 328;":"3,2 λίτρα και 270 PS."}
for q,e in E.items():
    r=[x for x in B['eng'] if x[1]==q];assert len(r)==1,q;r[0][6]=e
cap=lambda s:s[0].upper()+s[1:] if re.match('πρώτο |κλασικ',s) else s
for c,rs in B.items():
    for r in rs:
        if r[1].startswith('Ποιο από') and r[2]=='Lamborghini Aventador' and '690' in r[6]:r[6]='Περίπου 700 PS.'
        o=r[2];r[2:6]=[cap(x) for x in r[2:6]];r[6]=r[6].strip()
        for x in J:
            if x['question']==r[1] and x['answer']==o:x['answer']=r[2]
        assert r[6] and len(set(r[2:6]))==4,r
open('../questions.js','w').write(t[:t.index('const BANK')]+"const BANK={\n"+",\n".join(c+":[\n"+",\n".join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in rs)+"\n]" for c,rs in B.items())+"};\n")
json.dump(J,open('checked.json','w'),ensure_ascii=False,indent=0)
import collections;a=[r for rs in B.values() for r in rs];k=[(r[1],r[2],r[7] if len(r)>7 else '',tuple(sorted(r[3:6]))) for r in a]
print(len(a),len(set(k)),len(J),collections.Counter(r[0] for r in a),{c:len(r) for c,r in B.items()});print([q for q,n in collections.Counter((r[1],r[2]) for r in a).items() if n>1])
