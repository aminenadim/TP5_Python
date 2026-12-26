import logging
from functools import wraps

logger = logging.getLogger("banque")
_fichier = logging.FileHandler("erreurs.log", encoding="utf-8", delay=True)
_fichier.setFormatter(
    logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
)
logger.addHandler(_fichier)
logger.propagate = False


class TransactionException(Exception):
    """Classe de base des erreurs financières."""


class SoldeInsuffisantException(TransactionException):
    pass


class MontantNegatifException(TransactionException):
    """Montant négatif ou nul."""


def journaliser(methode):
    """Écrit l'erreur dans le fichier, puis la relance."""
    @wraps(methode)
    def enveloppe(self, montant):
        try:
            return methode(self, montant)
        except TransactionException as e:
            logger.error("%s | %s(%s) | %s : %s", self.nom, methode.__name__,
                         montant, type(e).__name__, e)
            raise
    return enveloppe


class CompteBancaire:
    def __init__(self, nom, solde=0):
        self.nom = nom
        self.solde = solde

    @staticmethod
    def _verifier(montant):
        if montant <= 0:
            raise MontantNegatifException("Le montant doit être positif.")

    @journaliser
    def deposer(self, montant):
        self._verifier(montant)
        self.solde += montant

    @journaliser
    def retirer(self, montant):
        self._verifier(montant)
        if montant > self.solde:
            raise SoldeInsuffisantException(
                "Solde insuffisant pour ce retrait."
            )
        self.solde -= montant

    def afficher(self):
        print(f"Compte: {self.nom}, Solde: {self.solde}€")


if __name__ == "__main__":
    try:
        compte = CompteBancaire("Alice", 100)
        compte.afficher()
        compte.retirer(150)
    except SoldeInsuffisantException as e:
        print("Erreur:", e)

    try:
        compte.deposer(-20)
    except TransactionException as e:
        print("Erreur:", e)

    compte.afficher()
