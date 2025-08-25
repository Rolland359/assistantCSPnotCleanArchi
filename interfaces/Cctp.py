# coding: utf-8
import os
import openpyxl
from tkinter import *
from tkinter import messagebox
import customtkinter as ctk
from tkinter import filedialog
import time
from tkinter import simpledialog
import ImageLoad as iml

class Cctp:
    
    def __init__(self, master):
        self.master = master
        self.root = ctk.CTkToplevel(master)
        self.root.title("CCTP")
        self.root.tk.call('wm', 'iconbitmap', self.root._w, iml.logo_icon)  # Définir l'icône
        self.root.geometry("500x200")
        self.root.resizable(False, False)

        # Assurez-vous que la fenêtre Cctp reste au-dessus de la fenêtre principale
        self.root.transient(self.master)
        self.root.grab_set()

        # initialisation des variables générales :
        self.cctp_link_var = StringVar(value="C:/")
        self.extracter_file_var = StringVar(value="D:/")
        self.status_var = StringVar(value="En attente de status")

        # variables pour conteneur du image folder :
        self.folder_icon = iml.folder_icon
        # Lien CCTP Entry box :
        cctp_label = ctk.CTkLabel(self.root, text="Cctp :")
        cctp_label.pack(padx=12, pady=(2,0), side="top", anchor="w")
        cctp_frame = ctk.CTkFrame(self.root)
        cctp_frame.pack(padx=5, side="top", anchor="n", fill="x", expand=False)

        self.cctp_link_entry = ctk.CTkEntry(cctp_frame, textvariable=self.cctp_link_var)
        self.cctp_link_entry.pack(padx=8, side="left", fill="x", expand=True)

        self.cctp_link_button = ctk.CTkButton(cctp_frame, text="CCTP", width=40, height=20, image=self.folder_icon, command=self.change_cctp_dir)
        self.cctp_link_button.pack(padx=8, side="right")

        # Extracted file Entry box :
        extracted_label = ctk.CTkLabel(self.root, text="Extracted file :")
        extracted_label.pack(padx=12, pady=(2,0), side="top", anchor="w")
        extracted_frame = ctk.CTkFrame(self.root)
        extracted_frame.pack(padx=5, pady=5, side="top", anchor="n", fill="x", expand=False)

        self.extracted_file_entry = ctk.CTkEntry(extracted_frame, textvariable=self.extracter_file_var)
        self.extracted_file_entry.pack(padx=8, side="left", fill="x", expand=True)

        self.extracted_file_button = ctk.CTkButton(extracted_frame, text="EXTF", width=40, height=20, image=self.folder_icon, command=self.change_extf_dir)
        self.extracted_file_button.pack(padx=8, side="right")

        # Configuration de la barre de statut
        self.status_label = ctk.CTkLabel(self.root, textvariable=self.status_var)
        self.status_label.pack(padx=5, side="bottom", anchor="w")

        # insertion des deux bouton lancement et anulé :
        run_button_frame = ctk.CTkFrame(self.root)
        run_button_frame.pack(padx=5, pady=5, side="bottom", anchor="e", expand=False)

        self.cancel_button = ctk.CTkButton(run_button_frame, text="CANCEL",width=60 , command=self.root.destroy, text_color="red", fg_color="white", hover_color="black")
        self.cancel_button.pack(side="right", padx=(0,8))
        self.run_button = ctk.CTkButton(run_button_frame, text="LANCER",width=60 , command=self.runAp, fg_color="#34A457")
        self.run_button.pack(side="right", padx=8)

        self.root.mainloop()

    def change_cctp_dir(self):
        lien = filedialog.askdirectory(initialdir="D:/")
        self.cctp_link_var.set(lien)

        if lien:
            self.status_var.set("CCTP directory set to: " + lien+"...")
        else:
            self.status_var.set("No directory selected for CCTP.")
        self.cctp_link_entry.delete(0, END)
        self.cctp_link_entry.insert(0, lien)
        self.cctp_link_entry.update()

    def change_extf_dir(self):
        lien = filedialog.askdirectory(initialdir="D:/")
        self.extracter_file_var.set(lien)
        if lien:
            self.status_var.set(f"Extracted file directory set to: {lien}...")
        else:
            self.status_var.set("No directory selected for extracted file.")
        self.extracted_file_entry.delete(0, END)
        self.extracted_file_entry.insert(0, lien)
        self.extracted_file_entry.update()

    def maj_stat(self, message):
        self.status_var.set(message)
        self.status_label.update()
        time.sleep(2)

    def runAp(self):
        dossier_parent = self.cctp_link_var.get()
        # mis à jour de la status bar, pour le lancement du programme :
        self.maj_stat("Lancement du programme ...")

        annexe_1 = self.find_file(keyword="ANNEXE 1", parent=dossier_parent)
        if not annexe_1:
            self.maj_stat("ANNEXE 1 file not found.")
            self.root.quit()

        self.maj_stat(f"Fichier trouvé : {annexe_1}")
        dossier = str(simpledialog.askinteger("Num Dossier !","Entrez le numéro du dossier : "))
        if not dossier:
            self.maj_stat("Erreur de la saisie, fin du programme...")
            time.sleep(3)
            self.root.quit()

        self.maj_stat(f"Vous avez selectionnée le dossier : {dossier}")

        wb1, sheet1 = self.load_workbook(os.path.join(dossier_parent,annexe_1), "PATRIMOINE COMPLET")
        if wb1 and sheet1:
            try:
                liste_result = self.search_results(sheet1, dossier)
                wb1.close()
            except Exception as e:
                self.maj_stat(f"L'erreur {e} est survenu ...")
                time.sleep(2)
                self.maj_stat(f"Fin du programme....")
        else:
            liste_result = []

        # <--- ETO ZANY ZAO -->
        if len(liste_result) > 1:
            self.maj_stat("Plusieurs Dossier découvert ...")
            time.sleep(1)
            choice = self.get_user_choice(liste_result)
            if not choice:  # Si l'utilisateur annule
                self.maj_stat("Aucune sélection effectuée. Fin du programme.")
                return
            dossier_vrai, agence, adresse = choice["Dossier"], choice["AGENCE"], choice["SITE"].split("(")[0].strip()

        elif len(liste_result) == 1:
            dossier_vrai, agence, adresse = liste_result[0][1], liste_result[0][2], liste_result[0][3].split("(")[0].strip()
            messagebox.showinfo("Ligne trouvé !", f"- Ligne : {liste_result[0][0]} \n- Dossier :  {liste_result[0][1]} \n- AGENCE : {liste_result[0][2]}")
        else:
            messagebox.showinfo("Aucun Dossier trouvé.","tsy hita ao amin'ny annexe 1 zany hoe tsy misy blem")
            self.maj_stat("Aucun Dossier trouvé dans l'annexe 1.")
            return


        agence = agence.replace("CŒUR", "COEUR").replace("D'AUB", "AUB")
        adresse = adresse.replace("SAINT", "ST")

        self.maj_stat(f"AGENCE : {agence}")

        nom = self.find_file(agence, parent=dossier_parent)
 
        if not nom:
            self.maj_stat(f"Aucun fichier annexe 2 trouvé pour l'agence : {agence}")
            messagebox.showwarning("Info", f"Aucun fichier annexe 2 trouvé pour l'agence : {agence}")
            self.maj_stat("Misy ao amin'ny annexe 1 fa tsy misy ao amin'ny annexe 2 remonténa ilay blem")
            time.sleep(2)
            return  # Arrêtez l'exécution de la méthode

        # Vérifiez si le fichier existe avant de le charger
        file_path = os.path.join(dossier_parent, nom)
        self.maj_stat(f"Fichier extracté dans : {self.extracter_file_var.get()}")
        if not os.path.exists(file_path):
            self.maj_stat(f"Le fichier {file_path} est introuvable.")
            messagebox.showerror("Erreur", f"Le fichier {file_path} est introuvable.")
            return  # Arrêtez l'exécution de la méthode

        # Charger le fichier Excel
        try:
            wb2 = openpyxl.load_workbook(file_path)
        except Exception as e:
            self.maj_stat(f"Erreur lors du chargement du fichier : {e}")
            messagebox.showerror("Erreur", f"Erreur lors du chargement du fichier : {e}")
            return
        
        feuille_trouve = False

        normalized_adresse = self.normalize_string(adresse)
        
        for ws in wb2.sheetnames:
            ws_adresse = self.normalize_string(ws.split("HP")[0].strip())
            ws_dossier = ws.split("HP")
            if ws_adresse in normalized_adresse or normalized_adresse in ws_adresse and str(dossier_vrai) in ws_dossier:
                self.maj_stat(f"Feuille trouvé : {ws}")
                messagebox.showinfo("Succes","Sady hita ao amin'ny annexe 1 zany izy\n no hita ao amin'ny annexe 2, \ntsy misy blem zany ...")
                feuille_trouve = True
                feuille2 = wb2[ws]
                break

        if not feuille_trouve:
            self.maj_stat("Aucun Feuille trouvé ...")
            messagebox.showerror("Erreur !","Misy ao amin'ny annexe 1 \nfa tsy misy ao amin'ny annexe 2\n remonténa ilay blem")
        else:
            self.copy_sheet_data(feuille2, f'{ws}.xlsx')

        wb2.close()


    def find_file(self, keyword, parent):
        return next((elm for elm in os.listdir(parent) if keyword in elm), None)

    def load_workbook(self, file, sheet_name):
        try:
            wb = openpyxl.load_workbook(file)
            sheet = wb[sheet_name]
            return wb, sheet
        except Exception as e:
            self.maj_stat(f"Error loading workbook or sheet: {e}")
            return None, None

    def search_results(self, sheet, dossier):
        results = []
        for i in range(1, sheet.max_row + 1):
            cell_value = sheet.cell(i, 1).value
            if cell_value and dossier in str(cell_value):
                agence_value = sheet.cell(i, 6).value
                site_value = sheet.cell(i, 3).value
                # vérifiez si site_value est Nont avant d'appeler replace
                site_value = site_value.replace("\n", " ") if site_value else ""
                results.append((i, cell_value, agence_value, site_value))
        return results

    def get_user_choice(self, results):
        dict_result = {str(elm[0]): {"Dossier": elm[1], "AGENCE": elm[2], "SITE": elm[3]} for elm in results}

        while True:  # Boucle pour demander un ID valide
            prompt_text = "\n".join([f"ID: {elm[0]} \tDossier : {elm[1]} \tAGENCE : {elm[2]} \tSITE : {elm[3]}" for elm in results])
            id_choice = simpledialog.askinteger("IDX", f"Entrer l'ID qui correspond exactement à votre dossier :\n\n{prompt_text}")
            if id_choice is None:  # Si l'utilisateur annule
                messagebox.showerror("Erreur", "Aucune sélection effectuée. Opération annulée.")
                return None
            if str(id_choice) in dict_result:  # Vérifiez si l'ID existe
                return dict_result[str(id_choice)]
            else:
                messagebox.showerror("Erreur", f"L'ID {id_choice} n'est pas valide. Veuillez réessayer.")

    def copy_sheet_data(self, source_sheet, target_file):
        new_workbook = openpyxl.Workbook()
        new_worksheet = new_workbook.active
        new_worksheet.title = source_sheet.title

        for row in source_sheet.iter_rows(values_only=True):
            new_worksheet.append(row)

        path_file = os.path.join(self.extracter_file_var.get(),target_file)
        new_workbook.save(path_file)

    def normalize_string(self, s):
        return s.replace("-", "").replace("  ", " ").upper()

if __name__ == "__main__":
    Cctp()