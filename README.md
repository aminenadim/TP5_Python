# TP5 Python : gestion des exceptions

## Exercice 1 : compte bancaire
`exercice1_exceptions.py` : hiérarchie `TransactionException` et journal `erreurs.log`.

## Exercice 2 : réservation
`exercice2_reservation.py` : validation des réservations, journal, file d'attente, identifiants.

## Exercice 3 : import CSV
Dossier `exercice3_csv/` :
- `csv_reader.py` : fonction `charger_csv()` et exceptions
- `main.py` : point d'entrée et messages utilisateur
- `tests_csv.py` : tests unitaires
- `articles.csv` : exemple de données

## Exécution
```bash
python exercice1_exceptions.py
python exercice2_reservation.py

cd exercice3_csv
python main.py articles.csv
python -m unittest tests_csv -v
```
