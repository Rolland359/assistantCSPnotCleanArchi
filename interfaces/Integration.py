# coding: utf-8
import os
from tkinter import *
from tkinter import messagebox
import customtkinter as ctk
from tkinter import filedialog
import time
import packages.ImageLoad as iml
from datetime import datetime
import shutil

class Integration:
    
    def __init__(self, master):
        self.master = master
        self.root = ctk.CTkToplevel(master)
        self.root.title("INTEGRATION")
        self.root.iconbitmap(iml.logo_icon)  # Définir l'icône
        self.root.geometry("400x400")
        self.root.resizable(False, False)

        # Assurez-vous que la fenêtre Integration reste au-dessus de la fenêtre principale
        self.root.transient(self.master)


        # initialisation des variables générales :
        self.source_file_var = StringVar(value="C:/")
        self.status_var = StringVar(value="Waitting ...")
        self.all_selected = False
        self.selected_list= []
        self.checkbox_list = []
        self.checkbox_vars = []

        # variables pour conteneur du image folder :
        self.folder_icon = iml.folder_icon
        # Lien Source Entry box :
        source_label = ctk.CTkLabel(self.root, text="Source :")
        source_label.pack(padx=12, pady=(2,0), side="top", anchor="w")
        source_frame = ctk.CTkFrame(self.root)
        source_frame.pack(padx=5, side="top", anchor="n", fill="x", expand=False)

        self.source_file_entry = ctk.CTkEntry(source_frame, textvariable=self.source_file_var)
        self.source_file_entry.pack(padx=8, side="left", fill="x", expand=True)

        self.copy_file_button = ctk.CTkButton(source_frame, text="Push", width=40, height=20, image=iml.integration_icon, command=self.copy_file)
        self.copy_file_button.pack(padx=8, side="right")

        self.source_file_button = ctk.CTkButton(source_frame, text="source", width=40, height=20, image=self.folder_icon, command=self.change_source_dir)
        self.source_file_button.pack(padx=8, side="right")

        # Configuration de la barre de statut
        self.status_label = ctk.CTkLabel(self.root, textvariable=self.status_var)
        self.status_label.pack(padx=12, side="bottom", anchor="sw")

        # création de deux frame le premier contenant du texte et un toggle button et le second 
        # contenant une liste de ctk-radio button :
        left_frame = ctk.CTkFrame(self.root)
        left_frame.pack(side="left", fill="y", pady=5, padx=(12,0), anchor="w")

            # créer deux boutton dans le left frame, le premier c'est pour generer les listes,
            # le second c'est pour toggle des listes
            # une troisième boutton pour réinitialiser
        self.generate_button = ctk.CTkButton(left_frame, text="Generer", command=self.generate)
        self.generate_button.pack(side="top", anchor="e", padx=2, pady=(5,0))
        self.toggle_button = ctk.CTkButton(left_frame, text="Select all", command=self.toggle)
        self.toggle_button.pack(side="top", anchor="w", padx=2, pady=5)
        self.clear_button = ctk.CTkButton(left_frame, text="CLEAR", command=self.clear_checkbox)
        self.clear_button.pack(side="top", anchor="w", padx=2)

        self.right_frame = ctk.CTkScrollableFrame(self.root)
        self.right_frame.pack(side="right", pady=5, padx=12, fill="both", expand=True)

        self.root.mainloop()

    def change_source_dir(self):
        try:
            lien = filedialog.askdirectory(initialdir=self.source_file_var.get())
        except:
            lien = filedialog.askdirectory(initialdir="C:/")
        self.source_file_var.set(lien)

        if lien:
            self.status_var.set("Src_dir set to : " + lien+"...")
        else:
            self.status_var.set("No directory selected for source.")
        self.source_file_entry.delete(0, END)
        self.source_file_entry.insert(0, lien)
        self.source_file_entry.update()

    def maj_stat(self, message):
        self.status_var.set(message)
        self.status_label.update()
        time.sleep(2)

    def check_on_value(self):
        for var in self.checkbox_vars:
            if var.get() == "off":
                self.all_selected = False      

    def toggle(self):
        self.check_on_value()
        if self.all_selected:
            for var in self.checkbox_vars:
                var.set("off")
            self.all_selected = False
        else:
            for var in self.checkbox_vars:
                var.set("on")
            self.all_selected = True
        
        self.update_toggle_button_text()
    
    def update_toggle_button_text(self):
        if self.all_selected:
            self.toggle_button.configure(text="Deselect all")
        else:
            self.toggle_button.configure(text="Select all")
        self.toggle_button.update()

    def copy_file(self):
        source_root = self.source_file_var.get() 
        list_val = self.get_selectec_list()
        if os.path.exists("D:/MEGA/M000"):
            destination_root = "D:/MEGA/M000"
        elif os.path.exists("D:/MEGA/FUTURMAP/M000/"):
            destination_root = "D:/MEGA/FUTURMAP/M000/"
        else:
            temp = os.makedirs("D:/MEGA/M000", exist_ok=True)
            destination_root = temp
        if not list_val:
            messagebox.showwarning("Aucun fichier sélectionné", "Veuillez sélectionner au moins un fichier.")
            return
        # Créer le dossier de destination s'il n'existe pas
        date = datetime.now().strftime("%d-%m-%y")
        borne_inf = source_root.index("(")-8
        borne_sup = source_root.index(")")+1
        projet = source_root[borne_inf:borne_sup]
        dossier = os.path.basename(source_root)

        destination = os.path.join(destination_root, date, projet, dossier)
        os.makedirs(destination, exist_ok=True)

        self.maj_stat(destination)

        for elm in os.listdir(source_root):
            if any(bat in elm for bat in list_val) :
                self.maj_stat(f"copie du fichier  : {elm}")
                shutil.copy2(os.path.join(source_root,elm), destination)

        self.maj_stat("tous les fichiers ont été copiées ...")
        os.startfile(destination)

    def get_selectec_list(self):
        self.selected_list.clear()
        for checkbox, var in zip(self.checkbox_list, self.checkbox_vars):
            if var.get():
                self.selected_list.append(checkbox.cget("text"))
        return self.selected_list if self.selected_list else None
        
    def generate(self):
        self.clear_checkbox()
        self.status_var.set("Generating ...")
        link = self.source_file_var.get()

        list_fichier = [f for f in os.listdir(link) if f.endswith(".rvt")]

        # Vérifier si le dossier source est vide
        if not list_fichier:
            messagebox.showwarning("Aucun fichier trouvé", "Aucun fichier trouvé dans le dossier source.")
            return
        else:
            # Créer une liste de cases à cocher pour chaque fichier
            for fichier in list_fichier:
                # Créer une variable pour chaque case à cocher
                var = BooleanVar()
                self.checkbox_vars.append(var)
                # Créer une case à cocher
                checkbox = ctk.CTkCheckBox(self.right_frame, text=fichier.replace(".rvt", ""), variable=var)
                checkbox.pack(anchor="w", fill="x",padx=8, pady=(8,0))
                self.checkbox_list.append(checkbox)


    def clear_checkbox(self):
        if len(self.checkbox_list)>0:
            # ÉTAPE CLÉ : DÉTRUIRE LES WIDGETS PRÉCÉDENTS
            for checkbox in self.checkbox_list:
                checkbox.destroy() # Détruit le widget de l'interface graphique

            # Ensuite, vider les listes de références Python
            self.checkbox_list.clear()
            self.checkbox_vars.clear()

if __name__ == "__main__":
    fen = Tk()
    Integration(fen)
    fen.mainloop()