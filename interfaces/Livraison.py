# -*- coding : utf-8 -*-
import os
import shutil
import zipfile
from tkinter import filedialog
from tkinter import *
import customtkinter as ctk
import time
from tkinter import messagebox
from tkinter import simpledialog
from customtkinter import CTkImage
from PIL import Image
import packages.ImageLoad as Iml

class Livraison:
        
    def __init__(self, master):
        self.master = master
        self.root = ctk.CTkToplevel(master)
        self.root.title("LIVRAISON")
        self.root.tk.call('wm', 'iconbitmap', self.root._w, "./asset/logo.ico")  # Définir l'icône
        self.root.geometry("500x230")
        self.root.resizable(False, False)

        # Assurez-vous que la fenêtre Livraison reste au-dessus de la fenêtre principale
        self.root.transient(self.master)

        # initialisation des variables générales :
        self.source_link_var = StringVar()
        self.dest_file_var = StringVar(value=r"D:\MEGA\FUTURMAP\Livraison")
        self.name_var = StringVar()
        self.status_var = StringVar(value="En attente de status")

        # variables pour conteneur du image folder :
        self.folder_icon = Iml.folder_icon
        self.zip_icon = Iml.zip_icon
        self.name_icon = Iml.name_icon

        # Lien source Entry box :
        source_label = ctk.CTkLabel(self.root, text="Source :")
        source_label.pack(padx=12, side="top", anchor="w")
        source_frame = ctk.CTkFrame(self.root)
        source_frame.pack(padx=5, side="top", anchor="n", fill="x", expand=False)

        self.source_link_entry = ctk.CTkEntry(source_frame, textvariable=self.source_link_var)
        self.source_link_entry.pack(padx=8, side="left", fill="x", expand=True)

        self.source_link_button = ctk.CTkButton(source_frame, text="Source", width=50, height=20, image=self.folder_icon, command=self.change_source_dir)
        self.source_link_button.pack(padx=8, side="right")

        # Destination file Entry box :
        destination_label = ctk.CTkLabel(self.root, text="Destination folder :")
        destination_label.pack(padx=12, side="top", anchor="w")
        destination_frame = ctk.CTkFrame(self.root)
        destination_frame.pack(padx=5, pady=5, side="top", anchor="n", fill="x", expand=False)

        self.destination_folder_entry = ctk.CTkEntry(destination_frame, textvariable=self.dest_file_var)
        self.destination_folder_entry.pack(padx=8, side="left", fill="x", expand=True)

        self.destination_folder_button = ctk.CTkButton(destination_frame, text="Dest/n", width=50, height=20, image=self.folder_icon, command=self.change_dst_dir)
        self.destination_folder_button.pack(padx=8, side="right")

        nomenclature_label = ctk.CTkLabel(self.root, text="Nomenclature :")
        nomenclature_label.pack(padx=12, side="top", anchor="w")
        # insertion des deux bouton lancement et anulé :
        run_button_frame = ctk.CTkFrame(self.root)
        run_button_frame.pack(padx=5, pady=5, side="top", anchor="w", fill="x", expand=False)

        self.nomenclature_entry = ctk.CTkEntry(run_button_frame, textvariable=self.name_var)
        self.nomenclature_entry.pack(padx=8, side="left", fill="x", expand=True)
        self.cancel_button = ctk.CTkButton(run_button_frame, text="UPLOAD",width=80 , image=self.zip_icon, command=self.upload, text_color="white", hover_color="black")
        self.cancel_button.pack(side="right", padx=(0,8))
        self.run_button = ctk.CTkButton(run_button_frame, text="NOMER ",width=80 , image=self.name_icon, command=self.nomenclature)
        self.run_button.pack(side="right", padx=8)


        # Configuration de la barre de statut
        self.status_label = ctk.CTkLabel(self.root, textvariable=self.status_var)
        self.status_label.pack(padx=5, side="bottom", anchor="w")


        self.root.mainloop()

    def change_source_dir(self):
        src = self.source_link_var
        if src:
            lien = filedialog.askdirectory(initialdir=src.get())
        else:
            lien = filedialog.askdirectory(initialdir="Q:/GP/2025/")
        src.set(lien)

        if lien:
            self.status_var.set("source directory set to: " + lien+"...")
        else:
            self.status_var.set("No directory selected for source.")
        self.source_link_entry.delete(0, END)
        self.source_link_entry.insert(0, lien)
        self.source_link_entry.update()

    def change_dst_dir(self):
        lien = filedialog.askdirectory(initialdir="D:/")
        self.dest_file_var.set(lien)
        if lien:
            self.status_var.set(f"Destination file directory set to: {lien}...")
        else:
            self.status_var.set("No directory selected for destination file.")
        self.destination_folder_entry.delete(0, END)
        self.destination_folder_entry.insert(0, lien)
        self.destination_folder_entry.update()

    def maj_stat(self, message):
        self.status_var.set(message)
        self.status_label.update()
        time.sleep(2)

    def compresser_fichier(self, repertoire_source, nom_archive):
        try:
            with zipfile.ZipFile(nom_archive, "w", zipfile.ZIP_DEFLATED) as archive_zip:
                for file in os.listdir(repertoire_source):
                    chemin_fichier = os.path.join(repertoire_source, file)
                    if os.path.isfile(chemin_fichier):
                        archive_zip.write(chemin_fichier, file)
                        self.maj_stat(f"Ajouté {file} à l'archive.")
            messagebox.showinfo("Succès !!!", f"\nL'archive {nom_archive} contenant les fichier de \n{os.path.basename(repertoire_source)} \na été créer avec succès")
        except Exception as e:
            messagebox.showerror("Erreur 404 !", f"Une erreur s'ést produite lors de la compression :\{e}")
            self.maj_stat(f"Une erreur s'est produite lors de la compression : {e}")

    def nomenclature(self):
        # récupération du nom de projet et le nom du fichier:
        # récuperer le nom du projet:
        source_path = self.source_link_var.get()

        if source_path and "gp3d" in source_path.lower():
            projet = source_path.split("(")[1].split("_")[1]
        elif source_path:
            projet = source_path.split("(")[1].split("_")[0]
        else:
            messagebox.showerror("Erreur 500", "Veuillez selectionner le dossier source")
            return

            # vérifier si c'est un RC, 3D, ou 2D, pour le RC2 il faut vérifier manuellement :
        if "retour_client" in source_path.lower():
            travaux = "Corrigées"
        elif "_2D" in source_path:
            travaux = ""
        else:
            travaux = "RVT"

            # récuperer le nom du dossier :
        dossier = os.path.basename(source_path)
        if "rc02" in dossier.lower():
            try:
                split_path = source_path.split('/')
                if len(split_path) > 1:
                    dossier = f"R2_{split_path[-2]}"
                else:
                    split_path = source_path.split(r'\\')
                    if len(split_path) > 1:
                        dossier = f"R2_{split_path[-2]}"
                    else:
                        raise IndexError("Le chemin source est trop court pour extraire un dossier parent.")
            except IndexError:
                messagebox.showerror("Erreur", "Impossible de déterminer le dossier parent dans le chemin source.")
                return
        else:
            dossier = int(dossier)
            if "13H" in projet:
                dossier = str(dossier).zfill(3)
            else:
                dossier = str(dossier).zfill(4)

        if travaux == "":
            nom_du_fichier = f"{projet}_{dossier}.zip"
        else:
            nom_du_fichier = f"{projet}_{dossier}_{travaux}.zip"

        # mis à jour des variables et de l'affichage :
        self.name_var.set(nom_du_fichier)
        self.nomenclature_entry.delete(0, END)
        self.nomenclature_entry.insert(END, nom_du_fichier)

        self.maj_stat("Mis à jour du nom éfféctuée ...")

    def upload(self):
        #créer un fichier zip pour tout les fichier à l'intérieur:
        self.compresser_fichier(self.source_link_var.get(), os.path.join(self.dest_file_var.get(), self.name_var.get()))

if __name__ == "__main__":

    fen = Tk()
    top=Livraison(fen)
    fen.mainloop()
