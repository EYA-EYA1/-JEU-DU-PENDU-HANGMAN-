# ============================================================
# JEU DU PENDU (HANGMAN)
# ------------------------------------------------------------
# Auteur : Votre Nom
# Langage : Python 3
# Description :
#     Jeu du pendu en ligne de commande (CLI).
#     Le joueur doit deviner un mot secret lettre par lettre
#     avant d'épuiser toutes ses tentatives.
# ============================================================

import random


# ------------------------------------------------------------
# Liste des mots secrets
# ------------------------------------------------------------
MOTS_SECRETS = [
    "PYTHON",
    "ALGORITHME",
    "PROGRAMMATION",
    "ORDINATEUR",
    "DEVELOPPEMENT",
    "VARIABLE",
    "FONCTION",
    "BOUCLE",
    "DONNEES",
    "INTELLIGENCE"
]


# ------------------------------------------------------------
# Fonction : afficher l'état actuel du mot
# ------------------------------------------------------------
def afficher_mot(mot_secret, lettres_proposees):
    """
    Affiche le mot avec les lettres trouvées
    et des '_' pour les lettres non découvertes.
    """
    affichage = ""

    for lettre in mot_secret:
        if lettre in lettres_proposees:
            affichage += lettre + " "
        else:
            affichage += "_ "

    return affichage.strip()


# ------------------------------------------------------------
# Fonction : vérifier si le mot est complètement trouvé
# ------------------------------------------------------------
def mot_trouve(mot_secret, lettres_proposees):
    """
    Retourne True si toutes les lettres du mot
    ont été découvertes.
    """
    for lettre in mot_secret:
        if lettre not in lettres_proposees:
            return False

    return True


# ------------------------------------------------------------
# Fonction principale du jeu
# ------------------------------------------------------------
def jouer():
    """
    Lance une partie du jeu du pendu.
    """

    mot_secret = random.choice(MOTS_SECRETS)

    tentatives_restantes = 7
    lettres_proposees = []

    print("\n" + "=" * 50)
    print("           BIENVENUE AU JEU DU PENDU")
    print("=" * 50)

    while tentatives_restantes > 0 and not mot_trouve(
        mot_secret,
        lettres_proposees
    ):

        print("\n" + "-" * 50)

        # Affichage de l'état actuel du mot
        print("Mot à deviner :")
        print(afficher_mot(mot_secret, lettres_proposees))

        # Affichage des informations utiles
        print(f"\nTentatives restantes : {tentatives_restantes}")

        if lettres_proposees:
            print(
                "Lettres proposées :",
                ", ".join(sorted(lettres_proposees))
            )
        else:
            print("Lettres proposées : Aucune")

        # Lecture de la saisie utilisateur
        lettre = input(
            "\nEntrez une lettre : "
        ).strip().upper()

        # Validation de la saisie
        if len(lettre) != 1 or not lettre.isalpha():
            print(
                "Erreur : veuillez saisir "
                "une seule lettre alphabétique."
            )
            continue

        # Vérification des doublons
        if lettre in lettres_proposees:
            print(
                "Cette lettre a déjà été proposée."
            )
            continue

        # Ajout à l'historique
        lettres_proposees.append(lettre)

        # Vérification de la lettre
        if lettre in mot_secret:
            print(
                f"Bonne réponse ! "
                f"La lettre '{lettre}' est présente."
            )
        else:
            tentatives_restantes -= 1
            print(
                f"Mauvaise réponse ! "
                f"La lettre '{lettre}' n'est pas présente."
            )

    # --------------------------------------------------------
    # Fin de partie
    # --------------------------------------------------------
    print("\n" + "=" * 50)

    if mot_trouve(mot_secret, lettres_proposees):
        print("🎉 VICTOIRE !")
        print(f"Le mot était : {mot_secret}")
    else:
        print("❌ DÉFAITE !")
        print(f"Le mot était : {mot_secret}")

    print("=" * 50)


# ------------------------------------------------------------
# Programme principal
# ------------------------------------------------------------
if __name__ == "__main__":

    while True:

        jouer()

        recommencer = input(
            "\nVoulez-vous rejouer ? (O/N) : "
        ).strip().upper()

        if recommencer != "O":
            print("\nMerci d'avoir joué. À bientôt !")
            break