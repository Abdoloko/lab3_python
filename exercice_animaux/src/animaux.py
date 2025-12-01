class Animal:
    def parler(self):
        raise NotImplementedError("Cette méthode doit être redéfinie")


class Chien(Animal):
    def parler(self):
        return "Ouaf !"


class Chat(Animal):
    def parler(self):
        return "Miaou !"


# Extension : Vache
class Vache(Animal):
    def parler(self):
        return "Meuh !"


# Exemple de duck typing : Robot
class Robot:
    def parler(self):
        return "Bip bip !"


# Fonction utilitaire
def faire_parler(animal):
    print(animal.parler())
