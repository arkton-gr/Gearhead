# Gearhead

Παιχνίδι γνώσεων για αυτοκίνητα: 500 ερωτήσεις σε 7 κατηγορίες. Παίζει στον browser, χωρίς εγκατάσταση.

## Αρχεία

- `index.html`: το παιχνίδι
- `questions.js`: οι ερωτήσεις
- `sound.js`: ο ήχος του κινητήρα, παράγεται στον browser
- `img/`: φωτορεαλιστικές εικόνες αυτοκινήτου και κινητήρων
- `logo.png`: το λογότυπο
- `tools/render_logo.py`, `tools/make_logo.py`: το λογότυπο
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
- Εικόνες κινητήρων: δική μας παραγωγή
