# donnees.py : enregistrer et chercher les villes (fichier JSON)
import json

FICHIER = "villes.json"


def charger():
    try:
        with open(FICHIER, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("  Fichier abîmé, on repart d'une liste vide.")
        return []


def sauvegarder(villes):
    try:
        with open(FICHIER, "w", encoding="utf-8") as f:
            json.dump(villes, f, ensure_ascii=False, indent=4)
    except OSError:
        print("  Impossible d'enregistrer le fichier.")


def rechercher(villes, nom):
    for ville in villes:
        if ville["nom"].lower() == nom.strip().lower():
            return ville
    return None


def ajouter(villes, nouvelle):
    if nouvelle is None:
        return False
    for ville in villes:
        if ville["nom"] == nouvelle["nom"] and ville["pays"] == nouvelle["pays"]:
            return False
    villes.append(nouvelle)
    return True


if __name__ == "__main__":
    from api import chercher_ville

    villes = charger()
    ajouter(villes, chercher_ville("Tunis"))
    sauvegarder(villes)
    print(rechercher(villes, "tunis"))
