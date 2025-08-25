# coding : "UTF-8"
import os
import zipfile
import shutil
import openpyxl
import re
from tkinter import filedialog
from tkinter import *

def etape1(liste_dossier, root, lienFp, destination):
    # Copier tous les fichiers FP vers le dossier temporaire du disque D
    for dossier in os.listdir(root):
        if dossier in liste_dossier:
            lien_source = os.path.join(root, dossier, lienFp)
            print(lien_source)
            try :
                shutil.copytree(lien_source, os.path.join(destination, dossier))
            except :
                liste_fp_erreur.append(dossier)

def etape2(destination):
    # Décompresser tous les fichiers zip dans chaque dossier
    for root, _, files in os.walk(destination):
        for file in files:
            if file.endswith(".zip"):
                filepath = os.path.join(root, file)
                try:
                    with zipfile.ZipFile(filepath, "r") as zip_obj:
                        zip_obj.extractall(root)
                    os.remove(filepath)
                    print(f"Le fichier zip {file} a été extrait avec succès...")
                except zipfile.BadZipFile:
                    print(f"Fichier ZIP corrompu : {file}")
                except Exception as e:
                    print(f"Erreur lors de l'extraction de {file} : {e}")

def etape3(destination):
    # Décorticage des fichiers FP
    global liste_fp_erreur
    batiments_data = []
    individuels_data = []

    for root, _, files in os.walk(destination):
        for file in files:
            if "fiche patrimoine" in file.lower() and file.endswith(".xlsm"):
                doss = re.sub(r"(_v3|_2025|fiche patrimoine)", "", file.lower().replace(".xlsm", "")).strip().upper()
                fp = os.path.join(root, file)
                try:
                    wb = openpyxl.load_workbook(fp, data_only=True)
                except PermissionError:
                    print(f"Permission denied: {fp}")
                    liste_fp_erreur.append(doss)
                    continue
                # Récupérer et imprimer la liste des feuilles
                sheet_names = wb.sheetnames
                for sheet in sheet_names:
                    if doss[:4] in sheet:
                        # Si c'est des individuels
                        if "ind" in sheet.lower() or "pav" in sheet.lower():
                            ok = False
                            for cell in wb[sheet]["S:S"]:
                                valeur = cell.value
                                if valeur and "N° Entrée" not in str(valeur):
                                    #print(valeur)
                                    valeur_str = str(valeur).strip()
                                    match = re.search(r'\d+', valeur_str)  # Extract the match first
                                    if match:  # Ensure the match is not None
                                        number = match.group().zfill(2)
                                        individuels_data.append(f"{BC}\t{doss}\t3F {BC} {doss} PAVILLON {number}\tPAVILLON {number}\t01")
                                        ok = True
                            if ok == False:
                                for cell in wb[sheet]["M:M"]:
                                    val = cell.value
                                    if val and "-" in str(val):
                                        individuels_data.append(f"{BC}\t{doss}\t3F {BC} {doss} PAVILLON {val[-2:]}\tPAVILLON {val[-2:]}\t01")
                        # si c'est des box :
                        elif "box" in sheet.lower():
                            BAT = sheet.replace(doss, "").split("-")[-1]
                            batiments_data.append(f"{BC}\t{doss}\t3F {BC} {doss} GARAGE\tGARAGE\t00")
                        # Si c'est des bâtiments
                        else:
                            for row in wb[sheet].iter_rows(min_row=1, max_row=wb[sheet].max_row, min_col=2, max_col=3):
                                cell_b, cell_c = row
                                if cell_b.value and "Nombre de logements :" in str(cell_b.value):
                                    BAT = re.sub(r"(-|GARAGES)", lambda x: "GAR" if x.group() == "GARAGES" else "", sheet.replace(doss, ""))
                                    if str(BAT).isdigit():
                                        BAT = str(BAT).zfill(2)
                                    nb_logement = cell_c.value
                                    batiments_data.append(f"{BC}\t{doss}\t3F {BC} {doss} BATIMENT {BAT}\tBATIMENT {BAT}\t{str(nb_logement).zfill(2)}")

                wb.close()
                print(f"{file} a été parsé")
    print(liste_fp_erreur)

    # Écrire les résultats dans les fichiers
    with open("D:/decorticage_coll.txt", "w") as decortic:
        decortic.writelines("\n".join(batiments_data))

    with open("D:/decorticage_indiv.txt", "w") as indiv:
        indiv.writelines("\n".join(individuels_data))

def lecture_liste():
    """cette fonction permet de retourner une liste de dossier à copier dans un fichier texte"""
    # Masquer la fenêtre tkinter
    root = Tk()
    root.withdraw()
    
    # obtention du lien du fichier :
    file_link = filedialog.askopenfilename(title="ouvrir un fichier", initialdir="D:/Temporaire/", filetypes=(("text files", "*.txt"), ("all files", "*.*")))
    with open(file_link,"r") as temp_file :
        return [line.strip() for line in temp_file.readlines()]
    
# definition de variable globales :

destination_temp = "D:/Temporaire/3f/"
base_root = r"Q:\GP\2025\B25-0338(3F_STN_BC08)\1_Donnees_Brutes"
lien_vers_fp = "2.Patrimoine Numériques/2.1.Patrimoine/"
BC = "BC08"
liste_fp_erreur = []


if __name__ == "__main__":
    liste_dossier = lecture_liste()
    etape1(liste_dossier, base_root, lien_vers_fp, destination_temp)
    etape2(destination_temp)
    etape3(destination_temp)

    print("Terminée ...")
    input("Entré pour continuer")