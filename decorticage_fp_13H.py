# coding : "UTF-8"
# decorticage 13H

import os
import zipfile
import shutil
import openpyxl
import re
from tkinter import filedialog
from tkinter import *

def copier_fichiers_fp(liste_feuil_1, root, lienFp, destination, liste_dossier_erreur):
    for dossier in os.listdir(root):
        if dossier in liste_feuil_1:
            lien_source = os.path.join(root, dossier, lienFp)
            destination_path = os.path.join(destination, dossier)
            if os.path.exists(lien_source):
                if not os.listdir(lien_source):
                    print(f"Le répertoire {dossier} est vide.")
                    liste_dossier_erreur.append(dossier)
                else:
                    if os.path.exists(destination_path):
                        shutil.rmtree(destination_path)
                    shutil.copytree(lien_source, destination_path)
            else:
                liste_dossier_erreur.append(dossier)
    return liste_dossier_erreur

def decompresser_fichiers_zip(destination):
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

def lire_fichier_fp(fp, doss, batiments_data, bat2D_data, liste_fp_erreur):
    try:
        wb = openpyxl.load_workbook(fp, data_only=True)
        ws = wb["SOCIAL"]
        for row in range(55, 62):
            valeur = ws.cell(row, 2).value
            if valeur == "N° de Batiment :":
                for col in range(3, ws.max_column):
                    cell_value = ws.cell(row, col).value
                    if cell_value and isinstance(cell_value, str):  # Vérifie que cell_value est une chaîne
                        if str(ws.cell(row + 5, col).value) == "1":
                            ligne_3D = f"{BC}\t{str(doss).zfill(4)}\t13H {BC} {str(doss).zfill(4)} PAVILLON {cell_value.replace(doss, '').replace('-', '')}_3D\tPAVILLON {cell_value.replace(doss, '').replace('-', '')}\t{str(ws.cell(row + 5, col).value).zfill(2)}"
                        else:
                            ligne_3D = f"{BC}\t{str(doss).zfill(4)}\t13H {BC} {str(doss).zfill(4)} BATIMENT {cell_value.replace(doss, '').replace('-', '')}_3D\tBATIMENT {cell_value.replace(doss, '').replace('-', '')}\t{str(ws.cell(row + 5, col).value).zfill(2)}"
                        batiments_data.append(ligne_3D)
                        bat2D_data.append(ligne_3D.replace("_3D", "_2D"))
    except PermissionError:
        print(f"Permission denied: {fp}")
        liste_fp_erreur.append(doss)
    except Exception as e:
        print(f"Erreur lors de la lecture du fichier {fp} : {e}")
    finally:
        wb.close()

def etape3(destination):
    batiments_data = []
    bat2D_data = []
    liste_fp_erreur = []

    for root, _, files in os.walk(destination):
        for file in files:
            if "fp" in file.lower() and file.endswith(".xlsx"):
                doss = re.sub(r"(FP |fp |Fp)", "", file.lower().replace(".xlsx", "")).strip().upper()[:3]
                fp = os.path.join(root, file)
                lire_fichier_fp(fp, doss, batiments_data, bat2D_data, liste_fp_erreur)
    return batiments_data, bat2D_data

def verification(destination):
    batiments_data = []
    liste_fp_erreur = []

    for root, _, files in os.walk(destination):
        for file in files:
            if "fp" in file.lower() and file.endswith(".xlsx"):
                doss = re.sub(r"(FP |fp |Fp)", "", file.lower().replace(".xlsx", "")).strip().upper()[:3]
                fp = os.path.join(root, file)
                try:
                    wb = openpyxl.load_workbook(fp, data_only=True)
                    ws = wb["SOCIAL"]
                    lgt = 0
                    for row in range(55, 62):
                        valeur = ws.cell(row, 2).value
                        if valeur == "N° de Batiment :":
                            for col in range(3, ws.max_column):
                                cell_value = ws.cell(row, col).value
                                if cell_value:
                                    lgt += int(ws.cell(row+5,col).value)

                    ligne = f"{int(doss)}\t{lgt}"
                    batiments_data.append(ligne)
                except PermissionError:
                    print(f"Permission denied: {fp}")
                    liste_fp_erreur.append(doss)
                except Exception as e:
                    print(f"Erreur lors de la lecture du fichier {fp} : {e}")
                finally:
                    wb.close()
    return batiments_data


def recuperer_liste():
    """cette fonction permet de retourner une liste de dossier à copier dans un fichier texte"""
    # Masquer la fenêtre tkinter
    root = Tk()
    root.withdraw()
    
    # obtention du lien du fichier :
    file_link = filedialog.askopenfilename(title="ouvrir un fichier", initialdir="D:/Temporaire/", filetypes=(("text files", "*.txt"), ("all files", "*.*")))
    with open(file_link,"r") as temp_file :
        return [line.strip() for line in temp_file.readlines()]

def main():
    if not os.path.exists(base_root):
        print(f"Le chemin {base_root} n'existe pas.")
    else:
        #copier_fichiers_fp(liste_ando, base_root, lien_vers_fp, destination_temp, liste_dossier_erreur)
        #decompresser_fichiers_zip(destination_temp)
        batiments_data,bat2D_data = etape3(destination_temp)

        with open('D:/decorticage_13H.txt', "w") as fic:
            for ligne in batiments_data:
                fic.writelines(ligne + "\n")

        with open('D:/decorticage_13H_2D.txt', "w") as fic:
            for ligne in bat2D_data:
                fic.writelines(ligne + "\n")

        print(liste_dossier_erreur)
        print("Terminée ...")
        input("Entré pour continuer")



# Définition des variables globales :
destination_temp = "D:/Temporaire/13H/"
base_root = "Q:/GP/2025/B25-0084(GP3D_13H_STN_BC06)/1_Donnees_Brutes/00-BC07"
lien_vers_fp = "1. Pièces Générales/1.1. Documents généraux/1.1.1. Fiches patrimoniales"
BC = "BC07"
liste_dossier_erreur = []


if __name__ == "__main__":
    liste_ando = recuperer_liste()
    copier_fichiers_fp(liste_ando, base_root, lien_vers_fp, destination_temp, liste_dossier_erreur)
    decompresser_fichiers_zip(destination_temp)
    main()
    #verif = verification(destination_temp)

    #with open("D:/verif_13h_Nathalie.txt","w") as fic:
    #    for ligne in verif:
    #        fic.writelines(ligne + "\n")