import csv
import math


class CsvException(Exception):
    """Classe de base des erreurs d'import CSV."""


class FichierIntrouvableException(CsvException):
    pass


class LigneInvalideException(CsvException):
    pass


class PrixNegatifException(CsvException):
    """Prix négatif ou nul."""


def _lire_article(colonnes, numero):
    if len(colonnes) != 3:
        raise LigneInvalideException(
            f"Ligne {numero} : 3 colonnes attendues, {len(colonnes)} trouvées."
        )
    identifiant, nom, texte_prix = (c.strip() for c in colonnes)
    if not identifiant or not nom:
        raise LigneInvalideException(f"Ligne {numero} : id ou nom vide.")
    try:
        prix = float(texte_prix)
    except ValueError as e:
        raise LigneInvalideException(
            f"Ligne {numero} : prix non numérique ({texte_prix!r})."
        ) from e
    if not math.isfinite(prix):
        raise LigneInvalideException(f"Ligne {numero} : prix non valide.")
    if prix <= 0:
        raise PrixNegatifException(
            f"Ligne {numero} : le prix doit être supérieur à 0 ({prix})."
        )
    return {"id": identifiant, "nom": nom, "prix": prix}


def charger_csv(chemin):
    """Retourne la liste des articles ou lève une CsvException."""
    articles = []
    premiere = True
    try:
        with open(chemin, encoding="utf-8-sig", newline="") as fichier:
            lecteur = csv.reader(fichier, delimiter=";")
            for colonnes in lecteur:
                if not colonnes or (len(colonnes) == 1
                                    and not colonnes[0].strip()):
                    continue  # ligne vide
                entete = [c.strip().lower() for c in colonnes]
                if premiere and entete == ["id", "nom", "prix"]:
                    premiere = False
                    continue
                premiere = False
                articles.append(_lire_article(colonnes, lecteur.line_num))
    except FileNotFoundError as e:
        raise FichierIntrouvableException(
            f"Fichier introuvable : {chemin}"
        ) from e
    except (UnicodeDecodeError, csv.Error) as e:
        raise LigneInvalideException(f"Fichier illisible : {e}") from e
    return articles
