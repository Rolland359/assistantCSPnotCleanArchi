# coding: utf-8
# coding: utf-8
import os
import shutil
import openpyxl
import zipfile
import getpass
import concurrent.futures
from tkinter import *
from tkinter import messagebox
from tkinter import simpledialog
import customtkinter as ctk
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class Prepa3F(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)
        self.master = master
        self.liste_pas_de = []
        self.init_ui()

    def init_ui(self):
        """ initialisation de l'intérface utilisateur """
        self.root = ctk.CTkFrame(self.master)
        self.root.pack()

        # création de grand frame
        self.grand_frame = ctk.CTkFrame(self.root)
        self.grand_frame.pack(anchor="n", expand=True, fill="x")

        # Création du grand frame
        self.main_frame = ctk.CTkFrame(self.grand_frame)
        self.main_frame.pack(pady=2, padx=2, side=LEFT, anchor="nw", expand=True)

        liste_entry = ["PROJET :", "BC   :", "DOSSIER :"]
        self.entry_vars = []

        # Création des trois petits frames
        for i, label_texte in enumerate(liste_entry):
            frame = ctk.CTkFrame(self.main_frame)
            frame.pack(pady=2, padx=2, fill="x")

            label = ctk.CTkLabel(frame, text=label_texte)
            label.pack(side="left", padx=2, pady=2)

            entry = ctk.CTkEntry(frame)
            entry.pack(side="right", padx=2, pady=2)
            self.entry_vars.append(entry)

        # Pré-remplir le champ "PROJET" :
        self.entry_vars[0].insert(END,"3f")

        # Ajout d'un widget texte en dessous du main_frame
        self.text_widget = Text(self.root, wrap=WORD, bg="grey", cursor="arrow")
        self.text_widget.pack(pady=10, padx=2, fill="x")
        self.text_widget.tag_configure("green_consolas", font=("Consolas", 12, "bold"), foreground="blue")

        # SWITCH :
            # frame pour switch et bouton :
        self.fre = ctk.CTkFrame(self.grand_frame)
        self.fre.pack(pady=2, padx=2, side=RIGHT, fill="x", anchor="ne")

            # Ajout d'un CTkSwitch à droite du main_frame
        self.switch_frame = ctk.CTkFrame(self.fre)
        self.switch_frame.grid(row=0, pady=2, column=0)

        self.switch_label = ctk.CTkLabel(self.switch_frame, text="2025")
        self.switch_label.pack(side="left", padx=2, pady=2)

            # Création de la variable de contrôle pour le switch
        self.switch_var = StringVar(value="2025")
        self.switch_button = ctk.CTkSwitch(self.switch_frame, text="2024", variable=self.switch_var, onvalue="2024", offvalue="2025")
        self.switch_button.pack(anchor="center", padx=2, pady=2)

        # Button :
        self.boutton_frame = ctk.CTkFrame(self.fre)
        self.boutton_frame.grid(row=1, column=0)

        self.preparer_button = ctk.CTkButton(self.boutton_frame, text="PREPARER", command=self.preparation)
        self.preparer_button.pack(side="top", pady=5, padx=5, anchor="center")

        self.livrer_button = ctk.CTkButton(self.boutton_frame, text="LIVRER", command=self.livraison)
        self.livrer_button.pack(side="top", pady=5, padx=5, anchor="center")


        
    def reset(self):
        """Réinitialise les champs d'entrée et le texte."""
        for elm in self.entry_vars:
            elm.delete("0",END)
        self.text_widget.delete("1.0", "end")
        self.switch_var.set("2025")

    def get_data(self):
        """Retrieves data from entry fields and the switch."""
        projet = self.entry_vars[0].get()
        bc = "BC" + self.entry_vars[1].get().zfill(2)
        dossier = self.entry_vars[2].get()
        date = self.switch_var.get()
        return date, projet, bc, dossier

    def preparation(self):
        """Handles the delivery process."""
        self.text_widget.insert("end","\n################ PREPARATION #################\n\n", "green_consolas")
        date, projet, bc, dossier = self.get_data()
        self.prepa(date, projet, bc, dossier)

    def livraison(self):
        self.text_widget.insert("end","\n############### LIVRAISON ##################\n", "green_consolas")
        date, projet, bc, dossier = self.get_data()
        lien_projet, nom_projet = self.recherche_projet(projet, bc, date)

        if nom_projet:
            self.text_widget.insert("end", f"Le nom du projet : {nom_projet}\n", "green_consolas")
            self.root.update()
            os.startfile(os.path.join(lien_projet, "2_Preparation"))

    def recherche_projet(self, projet, bc, date):
        """
        Recherche un projet dans le disque Q: en utilisant le nom du projet,
        le numéro de BC.
        """
        dossier_source = os.path.join("Q:", "GP", date)
        projet_upper = projet.upper()
        bc_upper = bc.upper()

        try:
            liste_projet = [
                os.path.join(dossier_source, item)
                for item in os.listdir(dossier_source)
                if projet_upper in item.upper() and bc_upper in item.upper()
            ]
        except FileNotFoundError:
            self.text_widget.insert("end", f"Dossier source non trouvé : {dossier_source}\n", "green_consolas")
            self.root.update()
            return None, None # Gérer l'erreur et retourner None

        if len(liste_projet) > 1:
            self.text_widget.insert("end","Plusieurs projets correspondent à votre critère :\n", "green_consolas")
            self.root.update()
            for idx, elm in enumerate(liste_projet):
                self.text_widget.insert("end",f"\t{idx} : {os.path.basename(elm)}\n")
                self.root.update()
            try:
                id = simpledialog.askinteger("ID requests", "Entrez l'ID réel du projet que vous recherchez :")
                return liste_projet[id], os.path.basename(liste_projet[id])
            except (ValueError, IndexError):
                self.text_widget.insert("end","ID invalide.\n", "green_consolas")
                self.root.update()
                return None, None
        elif not liste_projet:
            self.text_widget.insert("end","AUCUN RÉSULTAT TROUVÉ \n--------------------\nFin de recherche projet ...\n", "green_consolas")
            self.root.update()
            return None, None # Retourner None pour les deux
        else:
            return liste_projet[0], os.path.basename(liste_projet[0]) # Retourner le chemin complet et le nom du projet

    def copie_donnees(self, source, destination, rep="", use_xcopy=False):
        """Copie un dossier source vers une destination (thread-safe). pour la preparation"""
        if not os.path.exists(source):
            self.liste_pas_de.append(f"pas de {rep}\n")
            return

        if os.path.exists(destination):
            self.text_widget.insert("end", f"Le dossier {os.path.basename(destination)} existe déjà.\n", "green_consolas")
            self.root.update()
            return

        try:
            if use_xcopy:
                os.makedirs(os.path.dirname(destination), exist_ok=True)
                os.system(f'xcopy "{source}" "{destination}" /s /i /y /q')
            else:
                shutil.copytree(source, destination)
            self.text_widget.insert("end", f"Le dossier {destination} a été créé avec succès.\n", "green_consolas")
            self.root.update()
        except OSError as e:
            self.text_widget.insert("end", f"Erreur lors de la copie : {e}\n", "green_consolas")
            self.root.update()
            logging.error(f"Error copying data: {e}")

    def recherche_db(self, dossier, parent):
        """Recherche un dossier dans un répertoire parent."""
        for root, dirs, _ in os.walk(parent):
            for dire in dirs:
                if dossier.upper() == dire.upper():
                    return os.path.join(root, dire)
        self.text_widget.insert("end", f"Aucun dossier {dossier} trouvé dans les données brutes...\n", "green_consolas")
        self.root.update()
        return None

    def decompose_fichier_zip(self, destination_donnee_brute):
        """Décompresse les fichiers ZIP et les supprime."""
        for root, _, files in os.walk(destination_donnee_brute):
            for file in files:
                if file.endswith(".zip"):
                    filepath = os.path.join(root, file)
                    try:
                        with zipfile.ZipFile(filepath, "r") as zip_obj:
                            zip_obj.extractall(root)
                        os.remove(filepath)
                        self.text_widget.insert("end", f"Le fichier zip {file} a été extrait avec succès...\n", "green_consolas")
                        self.root.update()
                    except zipfile.BadZipFile:
                        self.text_widget.insert("end", f"Fichier ZIP corrompu : {file}\n", "green_consolas")
                        self.root.update()
                    except Exception as e:
                        self.text_widget.insert("end", f"Erreur lors de l'extraction de {file} : {e}\n", "green_consolas")
                        self.root.update()

    def copier_photos_et_autres(self, source, destination, type_copie, clé=[]):
        """Copie les photos, façades/coupes ou plans de masse en utilisant le threading."""
        if os.path.exists(source):
            os.makedirs(destination, exist_ok=True)
            try:
                for root, _, files in os.walk(source):
                    # Si la liste clé est vide, copie tous les fichiers
                    if not clé:
                        for file in files:
                            shutil.copy2(os.path.join(root, file), destination)
                    # Sinon, applique les conditions de copie
                    elif any(clé_item.lower() in os.path.basename(root).lower() for clé_item in clé):
                        # Si le dossier contient une clé, copie tous les fichiers du dossier
                        for file in files:
                            shutil.copy2(os.path.join(root, file), destination)
                    else:
                        # Sinon, copie uniquement les fichiers contenant une clé
                        for file in files:
                            if any(clé_item.lower() in file.lower() for clé_item in clé):
                                shutil.copy2(os.path.join(root, file), destination)
            except Exception as e:
                self.text_widget.insert("end", f"Erreur lors de la copie d'un fichier {type_copie}: {e}\n", "green_consolas")
                self.root.update()
        else:
            self.liste_pas_de.append(f"Pas de {type_copie}\n")

    def maj_grille_controle(self, destination_preparation, dossier):
        """Met à jour la grille de contrôle Excel."""
        for elm in os.listdir(destination_preparation):
            if "Grille contrôle" in elm:
                src = os.path.join(destination_preparation, elm)
                dest = os.path.join(destination_preparation, elm.replace("XXXX", dossier))
                os.rename(src, dest)

                try:
                    wb = openpyxl.load_workbook(dest)
                    wb["Contrôle PM"]["C2"] = dossier
                    wb["Contrôle 2D"]["C2"] = dossier
                    wb.save(dest)
                    wb.close()
                except Exception as e:
                    self.text_widget.insert("end", f"Erreur lors de la mise à jour de la grille de contrôle : {e}\n", "green_consolas")
                    self.root.update()
                return

    def prepa(self, date1, projet1, bc1, dossier1):

        nom = "M" + getpass.getuser()
        source_dossier_xxx = r"C:\Futurmap\Outils\Preparation\Gestion de Patrimoine\XXX2"

        # recupere le lien et le nom du projet :
        lien_projet, nom_projet = self.recherche_projet(projet1, bc1, date1)

        if nom_projet:
            self.text_widget.insert("end", f"Le nom du projet : {nom_projet}\n", "green_consolas")
            self.root.update()

            source_initial_db = os.path.join(lien_projet, "1_Donnees_Brutes")

            destination_preparation = f"D:/{nom}/BuildingMap-2025/{nom_projet}/2_Preparation/{dossier1}"
            destination_donnee_brute = f"D:/{nom}/BuildingMap-2025/{nom_projet}/1_Donnees_Brutes/{dossier1}"

            # Copie du dossier xxx du disque C:/ vers le disque D:/
            self.copie_donnees(source_dossier_xxx, destination_preparation, use_xcopy=False)

            # recherche du donnée brute :
            source_initial_db = self.recherche_db(dossier1, source_initial_db)
            if not source_initial_db:
                self.text_widget.insert("end", "Fin du programme ...\n", "green_consolas")
                self.root.update()
            else:
                self.text_widget.insert("end", source_initial_db + "\n", "green_consolas")
                self.root.update()

            # Copie du donnée brute vers le disque D:/ - Utilisation de xcopy pour les données brutes
            self.copie_donnees(source_initial_db, destination_donnee_brute, use_xcopy=True)

            # copie du DB vers preparé :
            #       decompression de tous les fichiers zip dans chaque sous-dossier:
            self.decompose_fichier_zip(destination_donnee_brute)

                    # Définition des liens source et destination :
            # PHOTOS
            source_photos = os.path.join(destination_donnee_brute, "2.Patrimoine Numériques/2.4.Photos/")
            destination_photos = os.path.join(destination_preparation, "BATIMENT XX/Photos/Photos client/")
            # FACADE ET COUPE
            source_facade_coupe = os.path.join(destination_donnee_brute, "2.Patrimoine Numériques/2.3.Plans/")
            destination_facade_coupe = os.path.join(destination_preparation, "BATIMENT XX/Plans/Plans complémentaires/Façade et coupes/")
            # PLAN DE CADASTRE
            source_pC = os.path.join(destination_donnee_brute, "2.Patrimoine Numériques/2.2.Cadastre/")
            destination_pC = os.path.join(destination_preparation, "BATIMENT XX/Plans/Plans complémentaires/SITE/Plan de cadastre/")
            # PLAN DE MASSE
            source_pm = os.path.join(destination_donnee_brute, "2.Patrimoine Numériques/2.3.Plans/")
            destination_pm = os.path.join(destination_preparation, "BATIMENT XX/Plans/Plans complémentaires/SITE/")
            # FICHE PATRIMOINE
            source_fp = os.path.join(destination_donnee_brute, "2.Patrimoine Numériques/2.1.Patrimoine/")
            destination_fp = destination_preparation
            # DPE
            source_dpe = os.path.join(destination_donnee_brute, "1.Gestion technique/1.1.Diagnostics techniques/")
            destination_dpe = os.path.join(destination_preparation, "BATIMENT XX/Plans/Plans complémentaires/Détail pour habillage/DPE/")

            # LANCEMENTS DES COPIES:
            self.copier_photos_et_autres(source_photos, destination_photos, "Photos Clients")
            self.copier_photos_et_autres(source_dpe, destination_dpe, "DPE")
            self.copier_photos_et_autres(source_fp, destination_fp, "FICHE PATRIMOINE")
            self.copier_photos_et_autres(source_facade_coupe, destination_facade_coupe, "façades et coupes", ["façade", "coupe"])
            self.copier_photos_et_autres(source_pC, destination_pC, "Plans de Cadastre")
            self.copier_photos_et_autres(source_pm, destination_pm, "Plans de Masse",["masse"])


            # Mise à jour du Grille de contrôle:
            self.maj_grille_controle(destination_preparation, dossier1)

            # Gestion de la copie du FP qui est spéciale
            try:
                for elm in os.listdir(destination_donnee_brute):
                    if "Fiche Patri" in elm.upper():
                        shutil.copy2(os.path.join(destination_donnee_brute, elm), destination_preparation)
                    elif "Parcelles" in elm or "Cadastral" in elm:
                        shutil.copy2(os.path.join(destination_donnee_brute, elm), destination_pm+"/Plan cadastre")
                    else:
                        # eto mbola hitraitena cas hafa amin'ny manaraka 
                        pass
                self.text_widget.insert("end", "Fiche patrimoniale copiée\n", "green_consolas")
                self.root.update()
            except Exception as e:
                self.text_widget.insert("end", f"Erreur lors de la copie du FP : {e}\n", "green_consolas")
                self.root.update()

            # Affichier la liste pas de :
            for elm in self.liste_pas_de:
                self.text_widget.insert("end",elm,"green_consolas")
                self.root.update()

            # Ouvrir le DB sur le plan de Niveau, préparé sur le Plan à utiliser
            try:
                os.startfile(destination_donnee_brute)
                os.startfile(destination_preparation)
            except AttributeError:
                import subprocess
                subprocess.Popen(['xdg-open', destination_donnee_brute])
                subprocess.Popen(['xdg-open', destination_preparation])
            except OSError as e:
                self.text_widget.insert("end", f"Erreur lors de l'ouverture des dossiers : {e}\n", "green_consolas")
                self.root.update()
            self.text_widget.insert("end", "La préparation est terminée", "green_consolas")
            self.root.update()

            # PREPARATION PLAN DE MASSE:
            self.preparation_PLM(destination_preparation,destination_pm)

            # PREPARATION DOSSIER PLAN :
            self.preparation_dossier_plan(destination_donnee_brute, destination_preparation)

        else:
            self.text_widget.insert("end", "Vérifiez votre saisie ...\nFin du programme\n", "green_consolas")
            self.root.update()

    def preparation_PLM(self,destination_preparation,destination_pm):
        if not os.path.exists(destination_preparation):
            return
        
        if not os.path.exists(destination_pm):
            logging.error("destination plan de masse n'existe pas")
            return
        
        # 1. copie des fichier eo akaiky ny FP :
        for fichier in os.listdir(destination_preparation):
            if fichier.endswith("pdf") and ("cadastr" in fichier.lower() or "informationsparcelles" in fichier.lower()):
                try:
                    shutil.move(os.path.join(destination_preparation, fichier), os.path.join(destination_pm, "Plan cadastre"))
                except FileNotFoundError:
                    logging.error(f"Le fichier : {fichier} pose un problème pour le script...")
                    pass


        
        # 2. Classement des dossier dans le plans de masse :
        for files in os.listdir(destination_pm):
            if files.endswith(".pdf") or files.endswith(".dwg") or files.endswith(".dxf"):
                print(files)
                # 2.1 dossier Plan cadastre :
                if "topo" in files.lower() or "situation" in files.lower() or "informationsparcell" in files.lower() or "cadastr" in files.lower():
                    shutil.move(os.path.join(destination_pm, files), os.path.join(destination_pm,"Plan cadastre"))
                # 2.2 dossier Plan Aire:
                elif "masse" in files.lower() or "vert" in files.lower() or "ev " in files.lower():
                    shutil.move(os.path.join(destination_pm, files), os.path.join(destination_pm,"Plan Aire"))
                # 2.3 dossier Réseaux VRD
                elif "reseaux" in files.lower() or "vrd" in files.lower() or "voirie" in files.lower():
                    shutil.move(os.path.join(destination_pm, files), os.path.join(destination_pm,"Plan Réseaux VRD"))

    def deplacement(self, elm, source, dest):
        if os.path.exists(os.path.join(source, dest)):
            shutil.move(os.path.join(source, elm), os.path.join(source, dest, elm))
        else:
            os.makedirs(os.path.join(source, dest))
            shutil.move(os.path.join(source, elm), os.path.join(source, dest, elm))

    def preparation_dossier_plan(self, base_root, base_dest):
        lien_plan = base_root +"/2.Patrimoine Numériques/2.3.Plans"

        for elm in os.listdir(lien_plan):
            #  TRAITEMENT DES PLANS DE MASSES :
            if "masse" in elm.lower() or "assainissement" in elm.lower():
                try:
                    shutil.copytree(lien_plan+"/"+elm, base_dest+"/BATIMENT XX/Plans/Plans complémentaires/SITE/")
                except Exception as e:
                    print(e)
                self.deplacement(elm, lien_plan, "Plan de masse")
            # TRAITEMENT DES PLANS DE FACADES ET COUPES :
            elif "facades" in elm.lower() or "elevation" in elm.lower() or "coupes" in elm.lower() or "façades" in elm.lower():
                try:
                    shutil.copytree(lien_plan+"/"+elm, base_dest+"/BATIMENT XX/Plans/Plans complémentaires/Façade et coupes/")
                except Exception as e:
                    print(e)
                self.deplacement(elm, lien_plan, "Façade et coupes")
            # TRAITEMENTS DES PLANS DE NIVEAUX ET ETAGE :
            elif "r+" in elm.lower() or "comble" in elm.lower() or "rdc" in elm.lower() or "plan toit" in elm.lower() or "toiture" in elm.lower() or "attique" in elm.lower() or "etage" in elm.lower() or "sous-sol" in elm.lower() or "rdj" in elm.lower():
                try:
                    shutil.copytree(lien_plan+"/"+elm, base_dest+"/BATIMENT XX/Plans/Plans à utiliser/")
                except Exception as e:
                    print(e)
                self.deplacement(elm, lien_plan, "Niveau")
            # TRAITEMENTS DES PLANS DE NOTICES :
            elif "notice" in elm.lower():
                try:
                    shutil.copytree(lien_plan+"/"+elm, base_dest+"/BATIMENT XX/Plans/Plans complémentaires/Détail pour habillage/")
                except Exception as e:
                    print(e)
                self.deplacement(elm, lien_plan, "Notice")

    def info(self):
        messagebox.showinfo("info", "en cours de dev")


if __name__ == "__main__":
    Prepa3F()