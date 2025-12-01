from abc import ABC, abstractmethod

class Paiement(ABC):
    def __init__(self, montant: float):
        if montant <= 0:
            raise ValueError("Le montant doit être positif")
        self._montant = montant

    @abstractmethod
    def payer(self) -> str:
        pass


class CarteBancaire(Paiement):
    def __init__(self, montant, numero, cvv):
        super().__init__(montant)
        if len(str(numero)) != 16 or not str(numero).isdigit():
            raise ValueError("Numéro de carte invalide (16 chiffres attendus)")
        if len(str(cvv)) != 3 or not str(cvv).isdigit():
            raise ValueError("CVV invalide (3 chiffres attendus)")
        self._numero = numero
        self._cvv = cvv

    def payer(self) -> str:
        return f"Paiement CB de {self._montant:.2f}€ effectué avec succès."


class PayPal(Paiement):
    def __init__(self, montant, email, token):
        super().__init__(montant)
        self._email = email
        self._token = token

    def payer(self) -> str:
        return f"Paiement PayPal de {self._montant:.2f}€ effectué pour {self._email}."


class Crypto(Paiement):
    def __init__(self, montant, wallet_id, reseau):
        super().__init__(montant)
        self._wallet_id = wallet_id
        self._reseau = reseau

    def payer(self) -> str:
        return f"Paiement {self._reseau} de {self._montant:.2f}€ depuis {self._wallet_id} effectué."


# Fonction utilitaire
def traiter_paiements(liste_paiements):
    for paiement in liste_paiements:
        print(paiement.payer())
