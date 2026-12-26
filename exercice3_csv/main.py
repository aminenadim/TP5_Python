import logging
import sys

from csv_reader import (CsvException, FichierIntrouvableException,
                        LigneInvalideException, PrixNegatifException,
                        charger_csv)


def main(chemin):
    logging.basicConfig(
        filename="erreurs.log", encoding="utf-8",
        format="%(asctime)s | %(levelname)s | %(message)s",
    )
    try:
        articles = charger_csv(chemin)
    except FichierIntrouvableException as e:
        message = f"Vérifiez le chemin. {e}"
        erreur = e
    except LigneInvalideException as e:
        message = f"Corrigez le format du fichier. {e}"
        erreur = e
    except PrixNegatifException as e:
        message = f"Corrigez le prix. {e}"
        erreur = e
    except CsvException as e:
        message = f"Import impossible. {e}"
        erreur = e
    else:
        for article in articles:
            print(f"{article['id']} | {article['nom']} | "
                  f"{article['prix']:.2f}")
        return 0

    logging.error("%s : %s", type(erreur).__name__, erreur)
    print(message)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "articles.csv"))
