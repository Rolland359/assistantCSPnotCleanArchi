# coding: utf-8
import customtkinter as ctk
import os
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
from tkinter import simpledialog



class PrepaFinder(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)
        self.master = master
        self.root = ctk.CTkFrame(self.master)
        self.root.pack()
        
        self.espace_var = StringVar(value="3D")
        self.radio_var = StringVar(value="/1_Donnees_Brutes/")
        self.Date_var = StringVar(value="2025")
        self.entry_vars = []
        self.setup_ui()

    def setup_ui(self):
        """ Configuration de l'intérface utilisateur."""
        self.setup_radio_buttons()
        self.setup_main_frame()
        self.setup_text_widget()
        self.setup_right_frame()
        self.root.update()


    def setup_radio_buttons(self):
        radio_frame = ctk.CTkFrame(self.root)
        radio_frame.pack(anchor="n", padx=10, pady=10, expand=True, fill="x")

        radio_db = ctk.CTkRadioButton(radio_frame, text="Donnée Brute", variable=self.radio_var, value="/1_Donnees_Brutes/")
        radio_db.grid(row=0, column=0, padx=5, pady=5, sticky="ew")

        radio_preparation = ctk.CTkRadioButton(radio_frame, text="Préparation", variable=self.radio_var, value="/2_Preparation/")
        radio_preparation.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        radio_livraison = ctk.CTkRadioButton(radio_frame, text="Livraison", variable=self.radio_var, value="/6_Livraison/1_Livraison_Production/")
        radio_livraison.grid(row=0, column=2, padx=5, pady=5, sticky="ew")

        radio_frame.grid_columnconfigure(0, weight=1)
        radio_frame.grid_columnconfigure(1, weight=1)
        radio_frame.grid_columnconfigure(2, weight=1)

    def setup_main_frame(self):
        # Création du grand frame
        self.grand_frame = ctk.CTkFrame(self.root)
        self.grand_frame.pack(anchor="n", expand=True, fill="x")

        self.main_frame = ctk.CTkFrame(self.grand_frame, width=180)
        self.main_frame.pack(pady=2, padx=2, side=LEFT, anchor="nw", expand=True)

        liste_entry = ["PROJET :", "BC  :", "DOSSIER :"]

        # Création des trois petits frames
        for i in range(3):
            frame = ctk.CTkFrame(self.main_frame)
            frame.pack(pady=2, padx=2, fill="x")

            label = ctk.CTkLabel(frame, text=liste_entry[i])
            label.pack(side="left", padx=2, pady=2)

            entry = ctk.CTkEntry(frame)
            entry.pack(side="right", padx=2, pady=2)
            self.entry_vars.append(entry)

        # création de cadre d'image du switch button pour l'espace :
        espace_frame = ctk.CTkFrame(self.grand_frame)
        espace_frame.pack(pady=2, padx=2, side=LEFT, fill="both", anchor="nw")

        # eto mbola apina an'ilay cadre photo 2d/3d
        image_choisie = Image.open(f"./asset/recherche {self.espace_var.get()}.png")
        largeur_souhaitee = 70
        hauteur_souhaitee = 70
        image = image_choisie.resize((largeur_souhaitee, hauteur_souhaitee), Image.NEAREST)
        photo = ImageTk.PhotoImage(image)

        self.label = Label(espace_frame, image=photo)
        self.label.pack()

        switch_espace_frame = ctk.CTkFrame(espace_frame)
        switch_espace_frame.pack(pady=5, padx=5, side=BOTTOM, anchor="s", fill="x", expand=True)

        espace_label = ctk.CTkLabel(switch_espace_frame, text="3D")
        espace_label.pack(side="left", padx=15, pady=2)

        # Création de la variable de contrôle pour le switch
        self.espace_switch_button = ctk.CTkSwitch(switch_espace_frame, text="2D", variable=self.espace_var, onvalue="2D", offvalue="3D", command=self.changer_image)
        self.espace_switch_button.pack(side="right", padx=2, pady=2)

    def setup_text_widget(self):
        # Ajout d'un widget texte en dessous du main_frame
        self.text_widget = Text(self.root, wrap=WORD, bg="#101010", cursor="xterm")
        self.text_widget.pack(pady=10, padx=2, fill="x")
        self.text_widget.tag_configure("green_consolas", font=("Consolas", 14, "bold"), foreground="blue")

    def setup_right_frame(self):
        # frame pour switch et bouton :
        fre = ctk.CTkFrame(self.grand_frame)
        fre.pack(pady=2, padx=2, side=RIGHT, fill="x", anchor="ne")

        # Ajout d'un CTkSwitch à droite du main_frame
        switch_frame = ctk.CTkFrame(fre)
        switch_frame.grid(row=0, pady=2, column=0)

        switch_label = ctk.CTkLabel(switch_frame, text="2025")
        switch_label.pack(side="left", padx=2, pady=2)

        self.date_switch_button = ctk.CTkSwitch(switch_frame, text="2024", variable=self.Date_var, onvalue="2024", offvalue="2025")
        self.date_switch_button.pack(anchor="center", padx=2, pady=2)

        boutton_frame = ctk.CTkFrame(fre)
        boutton_frame.grid(row=1, column=0)

        search_button = ctk.CTkButton(boutton_frame, text="SEARCH ", command=self.recherche)
        search_button.pack(side="top", pady=5, padx=5, anchor="center")

        reset_button = ctk.CTkButton(boutton_frame, text="RESET", command=self.reset)
        reset_button.pack(side="top", pady=5, padx=5, anchor="center")

    def recherche_projet(self, projet, bc, espace="3D", date="2024"):
        dossier_source = os.path.join("Q:", "GP", date)
        liste_projet = []

        projet_upper = projet.upper()
        bc_upper = bc.upper()
        espace_upper = espace.upper()
        
        try:
            for item in os.listdir(dossier_source):
                item_upper = item.upper()
                if projet_upper in item_upper and bc_upper in item_upper:
                    #messagebox.showinfo("info", "recherche sur les autres projet 3D-2D")
                    if (espace_upper == "3D" and "_2D" not in item_upper) or (espace_upper == "2D" and "_2D" in item_upper):
                        liste_projet.append(os.path.join(dossier_source, item))
        except FileNotFoundError:
            self.text_widget.insert("end", f"Dossier source non trouvé : {dossier_source}\n", "green_consolas")
            self.root.update()
            return None, None

        if len(liste_projet) > 1:
            self.text_widget.insert("end", "Plusieurs projets correspondent à votre critère :\n", "green_consolas")
            self.root.update()
            for idx, elm in enumerate(liste_projet):
                self.text_widget.insert("end",f"\t{idx} : {os.path.basename(elm)}\n", "green_consolas")
                self.root.update()
            try:
                id = simpledialog.askinteger("Sélection de projet", "Entrez l'ID réel du projet que vous recherchez :", minvalue=0, maxvalue=len(liste_projet)-1)
                if id is not None:
                    return liste_projet[id], os.path.basename(liste_projet[id])
                else:
                    self.text_widget.insert("end","ID invalide.", "green_consolas")
                    return None, None
            except (ValueError, IndexError):
                self.text_widget.insert("end","ID invalide.", "green_consolas")
                return None, None
        elif not liste_projet:
            self.text_widget.insert("end","AUCUN PROJET TROUVÉ \n--------------------\nFin de recherche projet ...", "green_consolas")
            return None, None # Retourner None pour les deux
        else:
            return liste_projet[0], os.path.basename(liste_projet[0]) # Retourner le chemin complet et le nom du projet
        
    def recherche_db(self, dossier, parent):
        """Recherche un dossier dans un répertoire parent."""
        dossier_formate = str(dossier).zfill(4)
        for roots, dirs, _ in os.walk(parent):  # Ignorer les fichiers
            for dire in dirs:
                if dossier_formate == str(dire).zfill(4):
                    return os.path.join(roots, dire)
        self.text_widget.insert("end", f"Aucun dossier {dossier_formate} trouvé dans {parent}...\n", "green_consolas")
        self.root.update()
        return None
    
    def recherche(self):
        projet = str(self.entry_vars[0].get()).upper()
        bc = "BC"+str(self.entry_vars[1].get()).zfill(2)
        dossier = self.entry_vars[2].get()
        date = self.Date_var.get()
        espace = self.espace_var.get()

        # recherche du dossier parent dans Q:
        lien_projet, nom_projet = self.recherche_projet(projet, bc, espace=espace, date=date)

        if not lien_projet:
            self.text_widget.insert("end", "Aucun Projet trouvé ...\n", "green_consolas")
            self.text_widget.insert("end", "Fin du programme ...\n", "green_consolas")
            self.root.update()
            return
        else:
            self.text_widget.insert("end", "Le nom du projet dans Q: "+nom_projet+"\n", "green_consolas")

        # rechercher le dossier :
        lien_dossier = self.recherche_db(dossier, lien_projet+self.radio_var.get())

        if not lien_dossier:
            reponse = messagebox.askyesno("Ouvrir Projet","Voulez vous ouvrir la fenêtre du projet ?")
            if reponse and lien_projet: # Vérifie que lien_projet n'est pas None avant d'utiliser os.startfile
                os.startfile(lien_projet+str(self.radio_var.get())) # Ouvre le projet au lieu du dossier

            self.text_widget.insert("end", "Aucun Dossier trouvé ...\n", "green_consolas")
            self.text_widget.insert("end", "Fin du programme ...\n", "green_consolas")
            self.root.update()
        else:
            self.text_widget.insert("end", lien_dossier.replace("\\", "/").replace("Q:", "Q:/")+"\n", "green_consolas")
            self.root.update()
            os.startfile(lien_dossier)

    def reset(self):
        for entry in self.entry_vars:
            entry.delete(0, END)
        self.text_widget.delete("1.0", "end")
        self.Date_var.set("2025")
        self.radio_var.set("/1_Donnees_Brutes/")

    def changer_image(self):
        chemin_image = f"./asset/recherche {self.espace_var.get()}.png"  # Recuperer le chemin de l'image
        try:
            image = Image.open(chemin_image)
            image = image.resize((70, 70), Image.NEAREST)
            photo = ImageTk.PhotoImage(image)
            self.label.config(image=photo)
            self.label.image = photo  # Garder une référence
            self.root.update()  # Mettre à jour l'interface
        except FileNotFoundError:
            self.text_widget.insert("end",f"Fichier image non trouvé : {chemin_image}", "green_consolas")

    def maj_switch(self):
        if self.checkbox_var.get() == 1:
            self.espace_switch_button.configure(state="disable")
            self.root.update()
        
if __name__ == "__main__":
    PrepaFinder()