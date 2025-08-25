# coding: "utf-8"
import os

def formatage_dossier(dossier):
    """Formate le dossier sur 4 caractères avec des zéros en préfixe."""
    return str(dossier).zfill(4)

def recherche_db(dossier, parent):
    """Recherche un dossier dans un répertoire parent."""
    dossier_formate = formatage_dossier(dossier)
    for root, dirs, _ in os.walk(parent):  # Ignorer les fichiers
        for dire in dirs:
            if dossier_formate == formatage_dossier(dire):
                return os.path.join(root, dire)
    print(f"Aucun dossier {dossier} trouvé dans les données brutes...")
    return None

def get_user_input():
    date = input("Entrer la date [2024-2025]: ")
    saisie = input("Entrez le PROJET BC DOSSIER : ").split(" ")
    return date, saisie

def recherche_projet(projet, bc, espace="3D", date="2024"):
    """
    Recherche un projet dans le disque Q: en utilisant le nom du projet,
    le numéro de BC et l'espace (2D ou 3D).
    """
    dossier_source = os.path.join("Q:", "GP", date)
    liste_projet = []

    projet_upper = projet.upper()
    bc_upper = bc.upper()
    espace_upper = espace.upper()

    try:
        for item in os.listdir(dossier_source):
            item_upper = item.upper()
            if projet_upper in item_upper and bc_upper in item_upper:
                if (espace_upper == "3D" and "_2D" not in item_upper) or (espace_upper == "2D" and "_2D" in item_upper):
                    liste_projet.append(os.path.join(dossier_source, item))
    except FileNotFoundError:
        print(f"Dossier source non trouvé : {dossier_source}")
        return None, None # Gérer l'erreur et retourner None

    if len(liste_projet) > 1:
        print("Plusieurs projets correspondent à votre critère :")
        for idx, elm in enumerate(liste_projet):
            print(f"     {idx} : {os.path.basename(elm)}")
        try:
            id = int(input("Entrez l'ID réel du projet que vous recherchez :"))
            return liste_projet[id], os.path.basename(liste_projet[id])
        except (ValueError, IndexError):
            print("ID invalide.")
            return None, None
    elif not liste_projet:
        print("AUCUN PROJET TROUVÉ \n--------------------\nFin de recherche projet ...")
        return None, None # Retourner None pour les deux
    else:
        return liste_projet[0], os.path.basename(liste_projet[0]) # Retourner le chemin complet et le nom du projet


if __name__ == "__main__":
    os.system("color a")
    os.system("cls")

    mots_cles = input("Entrer les mots clés (projet BC espace[3D ou 2D]) séparés par un espace : ").split()

    if len(mots_cles) < 2:
        print("Veuillez entrer au moins le projet et le BC.")
        input()
        exit()

    projet_nom = mots_cles[0]
    bc_num = mots_cles[1]
    espace_val = mots_cles[2] if len(mots_cles) > 2 else "3D" # Valeur par défaut pour l'espace

    chemin_projet, nom_projet = recherche_projet(projet_nom, bc_num, espace_val)
    if chemin_projet:
        if isinstance(chemin_projet, list): # Gérer le cas de plusieurs résultats
            print("Veuillez affiner votre recherche.")
        else:
            os.startfile(chemin_projet) # Ouvrir directement le fichier/dossier
    else:
        print("Projet non trouvé.")

    input()