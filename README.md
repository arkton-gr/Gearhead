# Gearhead

Παιχνίδι γνώσεων για αυτοκίνητα: 1.200 ερωτήσεις σε 8 κατηγορίες. Παίζει στον browser και εγκαθίσταται σαν εφαρμογή, που δουλεύει και χωρίς ίντερνετ.

## Αρχεία

- `index.html`: το παιχνίδι
- `questions.js`: οι ερωτήσεις
- `sound.js`: ο ήχος του κινητήρα, παράγεται στον browser
- `img/share.jpg`: η εικόνα που φαίνεται όταν στέλνεις το link
- `img/intro.mp4`, `img/drift.mp4`: η εισαγωγή και το drift στο τέλος (ολόκληρο σε ρεκόρ, αλλιώς από το 1,9 δευτ.). Φτιάχνονται με `tools/render_intro.py`, `render_drift.py` και ο καπνός με τα `*_smoke.py`
- `sw.js`, `manifest.webmanifest`: εγκατάσταση και λειτουργία χωρίς ίντερνετ. Μετά από αλλαγή σε εικόνες, ανέβασε τον αριθμό στο `V` του `sw.js`
- `fonts/`: Geologica, άδεια SIL OFL 1.1
- `img/`: φωτορεαλιστικές εικόνες αυτοκινήτου και κινητήρων
- `logo.png`: το λογότυπο
- `tools/render_logo.py`, `tools/make_logo.py`: το λογότυπο
- `tools/render_garage.py`, `tools/make_garage.py`: τα χρώματα, οι ζάντες και τα φώτα του γκαράζ
- `tools/render_car.py`, `tools/render_engine.py`: η παραγωγή των εικόνων με Blender (`pip install bpy`)
- `tools/`: τα προγράμματα που έφτιαξαν και έλεγξαν τις νέες ερωτήσεις
- `tools/checked.json`: ποιες ερωτήσεις έχουν ελεγχθεί με εξωτερική πηγή (`checked: true`)

## Νέα ερώτηση

Μία γραμμή στο `questions.js`:

`[δυσκολία 1-3, "ερώτηση", "σωστή", "λάθος", "λάθος", "λάθος", "εξήγηση"]`

## Πηγές

- Τεχνικά στοιχεία: [vehicle-makes-models](https://github.com/gor3a/vehicle-makes-models), άδεια ODbL 1.0, με αρχική πηγή το autoevolution.com
- Formula 1: [F1DB](https://github.com/f1db/f1db), άδεια CC BY 4.0
- Μοντέλο αυτοκινήτου: [Car Concept](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/CarConcept), © 2024 Darmstadt Graphics Group GmbH, Eric Chadwick, άδεια CC BY 4.0. Άλλαξαν το χρώμα, ο φωτισμός και αφαιρέθηκαν τα λογότυπα.
- Παλιό αυτοκίνητο στην κατηγορία Ιστορία: [Toy Car](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/ToyCar), άδεια CC0
- Εικόνες κινητήρων: δική μας παραγωγή

## Πρόκληση με link

Μετά από έναν Αγώνα φτιάχνεται link με τις 10 ερωτήσεις και το σκορ μέσα στη διεύθυνση (`#c=…`), χωρίς server. Αν αλλάξει το κείμενο ή η σωστή απάντηση μιας ερώτησης, τα παλιά link που την περιέχουν δεν ανοίγουν.
