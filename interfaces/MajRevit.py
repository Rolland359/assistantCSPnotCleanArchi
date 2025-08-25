#coding : "UTF-8"
import os
import shutil
from tkinter import *
from tkinter import messagebox


__doc = """
Ce programme permet de copier les extensions Revit vers l'emplacement du disque local (C:/)
"""

destination = "C:/Futurmap/Outils/Revit/PyRevit/Extensions/Revit.extension/"
sources = "./Revit/"

def majRevit():
    messagebox.showinfo("Maj revit", "Début du script")
    
    # Vérifie si le dossier source existe
    if not os.path.exists(sources):
        messagebox.showerror("Erreur", f"Le dossier source {sources} n'existe pas.")
        return

    # Vérifie si le dossier de destination existe, sinon le crée
    if not os.path.exists(destination):
        os.makedirs(destination)

    # Copie uniquement le contenu de Surface_GP.tab dans la destination
    for item in os.listdir(sources):
        source_path = os.path.join(sources, item)
        destination_path = os.path.join(destination, item)

        if os.path.isdir(source_path):
            if os.path.exists(destination_path):
                shutil.rmtree(destination_path)
            shutil.copytree(source_path, destination_path)


    messagebox.showinfo("SURFACE RVT", f"Le contenu de {os.path.basename(sources)} a été copié avec succès dans {destination}.\n\nFin du programme ...")


    if __name__ == "__main__":
        majRevit()