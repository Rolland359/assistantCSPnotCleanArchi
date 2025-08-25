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
from tkinter.simpledialog import askinteger
import customtkinter as ctk
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


class Prepa3D(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)
        self.master = master

        # création de la fenêtre principale :
        self.root = ctk.CTkFrame(self.master)
        self.root.pack()


        # <--- ETO AMIN'ITY MISY MIGRATION IMPORTANT MILA ATAO -->
        # Ajout du menu "Setting"
        #self.master.file_menu.add_command(label='Restaurer', command=self.reset)
        # <--- FIN DU MIGRATION IMPORTANT MILA ATAO -->

    
        # création de grand frame
        self.grand_frame = ctk.CTkFrame(self.root)
        self.grand_frame.pack(anchor="n", expand=True, fill="x")

        # Création du grand frame
        self.main_frame = ctk.CTkFrame(self.grand_frame)
        self.main_frame.pack(pady=2, padx=2, side=LEFT, anchor="nw", expand=True)

        liste_entry = ["PROJET :", "BC   :", "DOSSIER :"]
        self.entry_vars = []

        # Création des trois petits frames
        for i in range(3):
            frame = ctk.CTkFrame(self.main_frame)
            frame.pack(pady=2, padx=2, fill="x")

            label = ctk.CTkLabel(frame, text=liste_entry[i])
            label.pack(side="left", padx=2, pady=2)

            entry = ctk.CTkEntry(frame)
            entry.pack(side="right", padx=2, pady=2)
            self.entry_vars.append(entry)

        # Ajout d'un widget texte en dessous du main_frame
        self.text_widget = Text(self.root, wrap=WORD, bg="grey", cursor="arrow")
        self.text_widget.pack(pady=10, padx=2, fill="x")
        self.text_widget.tag_configure("green_consolas", font=("Consolas", 12, "bold"), foreground="blue")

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

        self.boutton_frame = ctk.CTkFrame(self.fre)
        self.boutton_frame.grid(row=1, column=0)

        self.preparer_button = ctk.CTkButton(self.boutton_frame, text="PREPARER", command=self.preparation)
        self.preparer_button.pack(side="top", pady=5, padx=5, anchor="center")

        self.livrer_button = ctk.CTkButton(self.boutton_frame, text="LIVRER", command=self.livraison)
        self.livrer_button.pack(side="top", pady=5, padx=5, anchor="center")



    def reset(self):
        for elm in self.entry_vars:
            elm.delete("0",END)
        self.text_widget.delete("1.0", "end")

    def get_data(self):
        """Retrieves data from entry fields and the switch."""
        projet = self.entry_vars[0].get()
        bc = "BC" + self.entry_vars[1].get().zfill(2)
        dossier = self.entry_vars[2].get()
        date = self.switch_var.get()
        return date, projet, bc, dossier

    def preparation(self):
        """Handles the delivery process."""
        self.text_widget.insert("end","################ PREPARATION #################\n\n", "green_consolas")
        date, projet, bc, dossier = self.get_data()
        self.prepa(date, projet, bc, dossier)

    def livraison(self):
        self.text_widget.insert("end","############### LIVRAISON ##################\n", "green_consolas")
        date, projet, bc, dossier = self.get_data()
        lien_projet, nom_projet = self.recherche_projet(projet, bc, "3D", date)

        if nom_projet:
            self.text_widget.insert("end", f"Le nom du projet : {nom_projet}\n", "green_consolas")
            self.root.update()
            os.startfile(os.path.join(lien_projet, "2_Preparation"))

    def recherche_projet(self, projet, bc, espace, date):
        """
        Recherche un projet dans le disque Q: en utilisant le nom du projet,
        le numéro de BC et l'espace (2D ou 3D).
        """
        dossier_source = os.path.join("Q:", "GP", date)
        projet_upper = projet.upper()
        bc_upper = bc.upper()
        espace_upper = espace.upper()

        try:
            liste_projet = [
                os.path.join(dossier_source, item)
                for item in os.listdir(dossier_source)
                if projet_upper in item.upper() and bc_upper in item.upper()
                and ((espace_upper == "3D" and "_2D" not in item.upper()) or (espace_upper == "2D" and "_2D" in item.upper()))
            ]
        except FileNotFoundError:
            self.text_widget.insert("end", f"Dossier source non trouvé : {dossier_source}\n", "green_consolas")
            self.root.update()
            return None, None # Gérer l'erreur et retourner None

        if len(liste_projet) > 1:
            self.text_widget.insert("end","Plusieurs projets correspondent à votre critère :\n", "green_consolas")
            self.root.update()
            for idx, elm in enumerate(liste_projet):
                self.text_widget.insert("end",f"     {idx} : {os.path.basename(elm)}")
                self.root.update()
            try:
                id = askinteger("selection de l'id projet","Entrez l'ID réel du projet que vous recherchez :")
                if id is not None and 0 <= id < len(liste_projet):
                    return liste_projet[id], os.path.basename(liste_projet[id])
                else:
                    self.text_widget.insert("end", "ID invalide.\n", "green_consolas")
                    self.root.update()
                    return None, None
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

    def formatage_dossier(self, dossier):
        """Formate le dossier sur 4 caractères avec des zéros en préfixe."""
        return str(dossier).zfill(4)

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
        dossier_formate = self.formatage_dossier(dossier)
        for root, dirs, _ in os.walk(parent):
            for dire in dirs:
                if dossier_formate == self.formatage_dossier(dire):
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

    def copier_photos_et_autres(self, source, destination, type_copie):
        """Copie les photos, façades/coupes ou plans de masse en utilisant le threading."""
        if not os.path.exists(source):
            self.liste_pas_de.append(f"Pas de {type_copie}\n")
            return

        os.makedirs(destination, exist_ok=True)

        for root, _, files in os.walk(source):
            for file in files:
                source_file = os.path.join(root, file)
                try:
                    shutil.copy2(source_file, destination)
                    self.text_widget.insert("end", f"Copié : {file} ({type_copie})\n", "green_consolas")
                except Exception as e:
                    error_message = f"Erreur lors de la copie de {file} ({type_copie}): {e}"
                    self.text_widget.insert("end", error_message + "\n", "green_consolas")
                    logging.error(error_message)
                finally:
                    self.root.update()

    def maj_grille_controle(self, destination_preparation, dossier):
        """Met à jour la grille de contrôle Excel."""
        for elm in os.listdir(destination_preparation):
            if "Grille contrôle Globale" in elm:
                src = os.path.join(destination_preparation, elm)
                dest = os.path.join(destination_preparation, elm.replace("XXXX", self.formatage_dossier(dossier)))
                os.rename(src, dest)

                try:
                    wb = openpyxl.load_workbook(dest)
                    if "Contrôle PM" in wb.sheetnames and "Contrôle Global" in wb.sheetnames:
                        wb["Contrôle PM"]["C2"] = self.formatage_dossier(dossier)
                        wb["Contrôle Global"]["D2"] = self.formatage_dossier(dossier)
                        wb.save(dest)
                    else:
                        self.text_widget.insert("end", "Feuilles manquantes dans le fichier Excel.\n", "green_consolas")
                        self.root.update()
                    wb.close()
                except Exception as e:
                    self.text_widget.insert("end", f"Erreur lors de la mise à jour de la grille de contrôle : {e}\n", "green_consolas")
                    self.root.update()
                return

    def prepa(self, date1, projet1, bc1, dossier1):

        nom = "M" + getpass.getuser()
        espace = "3D"
        source_dossier_xxx = r"C:\Futurmap\Outils\Preparation\Gestion de Patrimoine\XXXX"
        self.liste_pas_de = []

        # recupere le lien et le nom du projet :
        lien_projet, nom_projet = self.recherche_projet(projet1, bc1, espace, date1)

        if nom_projet:
            self.text_widget.insert("end", f"Le nom du projet : {nom_projet}\n", "green_consolas")
            self.root.update()

            source_initial_db = os.path.join(lien_projet, "1_Donnees_Brutes")

            destination_preparation = f"D:/{nom}/BuildingMap-2025/{nom_projet}/2_Preparation/{self.formatage_dossier(dossier1)}"
            destination_donnee_brute = f"D:/{nom}/BuildingMap-2025/{nom_projet}/1_Donnees_Brutes/{self.formatage_dossier(dossier1)}"

            # Copie du dossier xxx du disque C:/ vers le disque D:/
            if not os.path.exists(source_dossier_xxx):
                self.text_widget.insert("end", f"Le dossier source {source_dossier_xxx} n'existe pas.\n", "green_consolas")
                self.root.update()
                return
            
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
            source_photos = os.path.join(destination_donnee_brute, "1. Pièces Générales/1.1. Documents généraux/1.1.2 Photos/")
            destination_photos = os.path.join(destination_preparation, "BATIMENT 01/Photos/Photos client/")
            # FACADE ET COUPE
            source_facade_coupe = os.path.join(destination_donnee_brute, "1. Pièces Générales/1.2. Sites et architecture/1.2.3. Plans coupes-façades")
            destination_facade_coupe = os.path.join(destination_preparation, "BATIMENT 01/Plans/Plans complémentaires/Façade et coupes/")
            # CET
            source_cet = os.path.join(destination_donnee_brute, "1. Pièces Générales/1.3. Corps d'états techniques/")
            destination_cet = os.path.join(destination_preparation, "BATIMENT 01/Plans/1.3. Corps d'états techniques/")
            # PLAN DE MASSE
            source_pm = os.path.join(destination_donnee_brute, "1. Pièces Générales/1.2. Sites et architecture/1.2.1. Masse-Topo-VRD/")
            destination_pm = os.path.join(destination_preparation, "BATIMENT 01/Plans/Plans complémentaires/Plans de masse SITE/")
            # FICHE PATRIMOINE
            source_fp = os.path.join(destination_donnee_brute, "1. Pièces Générales/1.1. Documents généraux/1.1.1. Fiches patrimoniales/")
            destination_fp = destination_preparation
            # MENUISERIE
            source_men = os.path.join(destination_donnee_brute, "1. Pièces Générales/1.2. Sites et architecture/1.2.4. Plans menuiseries/")
            destination_men = os.path.join(destination_preparation, "BATIMENT 01/Plans/Plans complémentaires/Détail pour habillage/1.2.4. Plans menuiseries/")

            # LANCEMENTS DES COPIES AVEC THREAD :
            self.copier_photos_et_autres(source_photos, destination_photos, "Photos Clients")
            self.copier_photos_et_autres(source_facade_coupe, destination_facade_coupe, "façades et coupes")
            self.copie_donnees(source_cet, destination_cet, "CET", use_xcopy=True)
            self.copier_photos_et_autres(source_pm, destination_pm, "Plans de masse")
            self.copier_photos_et_autres(source_fp, destination_fp, "FICHE PATRIMOINE")
            self.copier_photos_et_autres(source_men, destination_men, "Menuiseries")

            # Mise à jour du Grille de contrôle:
            self.maj_grille_controle(destination_preparation, dossier1)

            # Gestion de la copie du FP qui est spéciale
            try:
                for elm in os.listdir(destination_donnee_brute):
                    if "FP" in elm.upper():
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



if __name__ == "__main__":
    root = ctk.CTk()
    app = Prepa3D(root)
    root.mainloop()