from animaux import Chien, Chat, Vache, Robot, faire_parler

if __name__ == "__main__":
    animaux = [
        Chien(),
        Chat(),
        Vache(),
        Chien(),
        Robot()  # Duck typing : pas héritage, mais compatible
    ]

    for a in animaux:
        faire_parler(a)
