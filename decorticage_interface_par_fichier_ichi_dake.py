# coding : "utf-8"
from openpyxl import *
import os
from tkinter import *
from tkinter import filedialog, ttk
import customtkinter as ctk
from PIL import Image, ImageTk

def obtenir_lien_dossier():
    fichier = filedialog.askopenfile(title="Sélectionner un fichier", filetypes=[("Tous les fichiers", "*.*")])
    if fichier:
        chemin.set(fichier.name)

root = ctk.CTk()
root.title("Decorticage de dossier")
root.iconbitmap("./logo.ico")
root.geometry("600x600")

chemin = StringVar(value="coucou")

# Création d'un Frame pour contenir le label et l'entrée
frame_top = ctk.CTkFrame(root)
frame_top.pack(padx=10, pady=10, fill="x", side=TOP)

# Ajout d'un label à l'intérieur du Frame
label_chemin_source = ctk.CTkLabel(frame_top, text="Chemin Source :")
label_chemin_source.pack(padx=5, pady=10, side=LEFT)

entry_chemin_source = ctk.CTkEntry(frame_top, textvariable=chemin)
entry_chemin_source.pack(padx=5, pady=10, fill="x", side=LEFT, expand=True)

# Charger l'image de l'icône de dossier
folder_icon = Image.open("./folder_icon.png")
folder_icon = folder_icon.resize((20, 20), Image.LANCZOS)
folder_icon = ImageTk.PhotoImage(folder_icon)

# Créer un bouton avec l'icône de dossier
boutton_chemin_source = ctk.CTkButton(frame_top, image=folder_icon, command=obtenir_lien_dossier, fg_color="lightgrey", text="", width=20, height=30)
boutton_chemin_source.pack(padx=5, pady=10, side=LEFT)

# Création d'un Frame pour contenir le Treeview
frame_treeview = ctk.CTkFrame(root)
frame_treeview.pack(padx=10, pady=10, fill="both", expand=True)

# Création du Treeview
tree = ttk.Treeview(frame_treeview, columns=("BC", "DOSSIER", "BLOC_NAME", "BATIMENT", "NB LGT"), show="headings")
tree.pack(fill="both", expand=True)

# Définition des en-têtes
tree.heading("BC", text="BC")
tree.heading("DOSSIER", text="DOSSIER")
tree.heading("BLOC_NAME", text="BLOC_NAME")
tree.heading("BATIMENT", text="BATIMENT")
tree.heading("NB LGT", text="NB LGT")

# Définition des colonnes
tree.column("BC", anchor=CENTER, width=10)
tree.column("DOSSIER", anchor=CENTER, width=40)
tree.column("BLOC_NAME", anchor=CENTER)
tree.column("BATIMENT", anchor=CENTER, width=60)
tree.column("NB LGT", anchor=CENTER, width=10)


root.mainloop()





