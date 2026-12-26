import logging
from collections import deque
from itertools import count

logger = logging.getLogger("reservation")
_fichier = logging.FileHandler("reservations.log", encoding="utf-8", delay=True)
_fichier.setFormatter(
    logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
)
logger.addHandler(_fichier)
logger.setLevel(logging.INFO)
logger.propagate = False


class ReservationException(Exception):
    """Classe de base des erreurs de réservation."""


class CapaciteDepasseeException(ReservationException):
    pass


class NombreInvalideException(ReservationException):
    pass


class NomClientInvalideException(ReservationException):
    pass


class Evenement:
    def __init__(self, nom, capacite):
        if capacite <= 0:
            raise NombreInvalideException("Capacité invalide.")
        self.nom = nom
        self.capacite = capacite
        self.places_reservees = 0
        self.reservations = {}       # identifiant -> (client, places)
        self.file_attente = deque()  # (identifiant, client, places)
        self._compteur = count(1)

    def reserver(self, nom_client, nb_places, attendre=False):
        try:
            self._valider(nom_client, nb_places)
            complet = self.places_reservees + nb_places > self.capacite
            if complet and not attendre:
                raise CapaciteDepasseeException("Capacité dépassée.")
        except ReservationException as e:
            logger.error("Refus | %r | %s places | %s", nom_client, nb_places, e)
            raise

        identifiant = f"R-{next(self._compteur):04d}"
        if complet:
            self.file_attente.append((identifiant, nom_client, nb_places))
            logger.info("Attente | %s | %s | %s places",
                        identifiant, nom_client, nb_places)
            print(f"{nom_client} est en file d'attente ({identifiant}).")
        else:
            self._confirmer(identifiant, nom_client, nb_places)
        return identifiant

    def _valider(self, nom_client, nb_places):
        if not isinstance(nom_client, str) or not nom_client.strip():
            raise NomClientInvalideException("Nom du client requis.")
        if not isinstance(nb_places, int) or nb_places <= 0:
            raise NombreInvalideException("Nombre de places invalide.")
        if nb_places > self.capacite:
            raise CapaciteDepasseeException("Capacité dépassée.")

    def _confirmer(self, identifiant, nom_client, nb_places):
        self.reservations[identifiant] = (nom_client, nb_places)
        self.places_reservees += nb_places
        logger.info("Confirmée | %s | %s | %s places",
                    identifiant, nom_client, nb_places)
        print(f"Réservation confirmée pour {nom_client} "
              f"({nb_places} places) : {identifiant}.")

    def annuler(self, identifiant):
        if identifiant not in self.reservations:
            logger.error("Annulation refusée | %s inconnu", identifiant)
            raise ReservationException("Réservation introuvable.")
        _, nb_places = self.reservations.pop(identifiant)
        self.places_reservees -= nb_places
        logger.info("Annulée | %s", identifiant)

        # La file est servie dans l'ordre d'arrivée
        while (self.file_attente and self.places_reservees
               + self.file_attente[0][2] <= self.capacite):
            self._confirmer(*self.file_attente.popleft())

    def afficher(self):
        print(f"Événement: {self.nom} — "
              f"{self.places_reservees}/{self.capacite} places réservées")


if __name__ == "__main__":
    event = Evenement("Concert", 5)
    try:
        event.reserver("", 2)
    except ReservationException as e:
        print("Erreur:", e)

    premiere = event.reserver("Ali", 4)
    try:
        event.reserver("Sara", 2)
    except CapaciteDepasseeException as e:
        print("Erreur:", e)

    event.reserver("Yassir", 3, attendre=True)
    event.annuler(premiere)
    event.afficher()
