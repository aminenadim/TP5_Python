import os
import tempfile
import unittest

from csv_reader import (FichierIntrouvableException, LigneInvalideException,
                        PrixNegatifException, charger_csv)


class TestChargerCsv(unittest.TestCase):
    def setUp(self):
        self.dossier = tempfile.TemporaryDirectory()
        self.addCleanup(self.dossier.cleanup)
        self.chemin = os.path.join(self.dossier.name, "test.csv")

    def ecrire(self, contenu):
        with open(self.chemin, "w", encoding="utf-8") as fichier:
            fichier.write(contenu)
        return self.chemin

    def test_fichier_valide(self):
        chemin = self.ecrire("id;nom;prix\n1;Stylo;2.5\n\n2;Cahier;10\n"
                             "3;Sac;150\n")
        articles = charger_csv(chemin)
        self.assertEqual(len(articles), 3)
        self.assertEqual(articles[0],
                         {"id": "1", "nom": "Stylo", "prix": 2.5})

    def test_fichier_absent(self):
        with self.assertRaises(FichierIntrouvableException):
            charger_csv(self.chemin)

    def test_lignes_invalides(self):
        for ligne in ("1;Stylo;abc", "1;Stylo", "1;Stylo;2;x",
                      ";Stylo;2", "1;Stylo;nan"):
            with self.subTest(ligne=ligne):
                with self.assertRaises(LigneInvalideException):
                    charger_csv(self.ecrire(ligne))

    def test_prix_negatif_ou_nul(self):
        for prix in ("-5", "0"):
            with self.subTest(prix=prix):
                with self.assertRaises(PrixNegatifException):
                    charger_csv(self.ecrire(f"1;Stylo;{prix}"))


if __name__ == "__main__":
    unittest.main()
