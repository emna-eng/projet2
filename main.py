# main.py : programme principal (menu)
from api import chercher_ville
from donnees import charger, sauvegarder, rechercher, ajouter


def formater(ville):
    return (f"{ville['nom']} ({ville['pays']}) - population : {ville['population']}"
            f" - latitude : {ville['latitude']}, longitude : {ville['longitude']}")


def afficher(villes):
    if not villes:
        print("  Aucune ville enregistrée.")
        return
    for ville in villes:
        print("  " + formater(ville))
    print(f"  Total : {len(villes)} ville(s)")


def ajouter_ville(villes):
    nom = input("Nom de la ville : ").strip()
    if nom == "":
        print("  Saisie vide.")
        return
    ville = chercher_ville(nom)
    if ville is None:
        return
    print("  " + formater(ville))
    if ajouter(villes, ville):
        sauvegarder(villes)
        print("  Ville ajoutée.")
    else:
        print("  Cette ville est déjà enregistrée.")


def rechercher_ville(villes):
    nom = input("Nom de la ville : ")
    ville = rechercher(villes, nom)
    if ville is None:
        print("  Ville non trouvée dans l'annuaire.")
    else:
        print("  " + formater(ville))


def main():
    villes = charger()
    while True:
        print("\n=== Annuaire de villes ===")
        print("1. Afficher")
        print("2. Ajouter")
        print("3. Rechercher")
        print("4. Quitter")
        choix = input("Votre choix : ").strip()
        if choix == "1":
            afficher(villes)
        elif choix == "2":
            ajouter_ville(villes)
        elif choix == "3":
            rechercher_ville(villes)
        elif choix == "4":
            break
        else:
            print("  Choix invalide, tapez 1, 2, 3 ou 4.")
    print("Au revoir !")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nAu revoir !")
        