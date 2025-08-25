# -*- coding: utf-8 -*-
import customtkinter as ctk
from tkinter import filedialog
from tkinter import messagebox
from tkinter import *
from tkinter import ttk
from tkinter.ttk import Notebook
import tkinter.font as tkFont
import os
import openpyxl
import re
import shutil
import zipfile
import logging
import getpass

# importer les modules de l'application :
from interfaces.Prepa3F import Prepa3F
from interfaces.PrepaFinder import PrepaFinder
from interfaces.MajRevit import majRevit
from interfaces.Prepa3D import Prepa3D
from interfaces.Cctp import Cctp
from interfaces.Livraison import Livraison
import interfaces.ImageLoad as Iml
from interfaces.Integration import Integration
from interfaces.ChecklistRc import main as chkmain

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


class MainApp():
    """ cette classe permet de regrouper l'ensemble des petites application de préparation de données
    """
    def __init__(self):

        ctk.set_appearance_mode("dark")  # system, dark, light
        ctk.set_default_color_theme("dark-blue") # blue , green, dark-blue

        # initialisation de la fenêtre principale :
        self.root = ctk.CTk()
        self.root.iconbitmap(Iml.logo_icon)
        self.root.title("Assistant Prépa")
        self.root.geometry("540x500")

        # création des variables d'images :
        self.livraison_icon = Iml.get_livraison_icon(master=self.root)
        self.fichier_icon = Iml.get_fichier_icon(self.root)
        self.integration_icon = Iml.get_integration_icon(self.root)
        self.maj_icon = Iml.get_maj_icon(self.root)

        # création d'une sttile de police perso :
        self.onglet_font = tkFont.Font(family="Helvetica", size=10)
        self.style = ttk.Style()

        self.style.configure("TNotebook.Tab", font=self.onglet_font)

        self.style.map("TNotebook.Tab",
                       relief=[("selected", "sunken")],
                       background=[("selected", "DodgerBlue")]
                       )

        # insertion des menus :
        self.creer_menu()

        # insertion des notes books :
        self.notebook = Notebook(self.root)
        self.notebook.pack( expand=True, fill=BOTH)

            # Notes book recherche DB :
        self.tab_finder = ctk.CTkFrame(self.notebook)
        self.notebook.add(self.tab_finder, text="Recherche")
        self.finder = PrepaFinder(self.tab_finder)
        self.finder.pack(fill="both", expand=True)
            # Notes book preparation 3F:
        self.tab_prepa3f = ctk.CTkFrame(self.notebook)
        self.notebook.add(self.tab_prepa3f, text="Prepa 3F")
        self.prepa3f = Prepa3F(self.tab_prepa3f)
        self.prepa3f.pack(fill="both", expand=True)
            # Notes book preparation 3D:
        self.tab_prepa3d = ctk.CTkFrame(self.notebook)
        self.notebook.add(self.tab_prepa3d, text="Prepa 3D")
        self.prepa3d = Prepa3D(self.tab_prepa3d)
        self.prepa3d.pack(fill="both", expand=True)
            # notes book decorticage :
        #self.tab_decorticage = ctk.CTkFrame(self.notebook)
        #self.notebook.add(self.tab_decorticage, text="Decorticage")
        # <-- ETO TOKONY APINA CLASS DECORTICAGE -->

            # Analyse RC :
            # Notes book settings :


        self.root.mainloop()
    # Methode de classes divers à implémenter
    def creer_menu(self):
        """ cette fonction permet de créer un menu"""
        # création de la barre de menu
        self.menu_bar = Menu(self.root, bd=0, tearoff=0)
        self.root.config(menu=self.menu_bar)

        # création du menu en cascade Fichier :
        self.file_menu = Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="Fichier", menu=self.file_menu)
        self.file_menu.add_command(label="Ouvrir un dossier", command=self.ouvrir_dossier)
        self.file_menu.add_command(label="Maj Revit", command=majRevit)
        self.file_menu.add_command(label="Cctp", command=lambda : Cctp(self.root))
        self.file_menu.add_command(label="Livraison",command=lambda : Livraison(self.root))
        self.file_menu.add_command(label="Integration",command=lambda : Integration(self.root))
        #self.file_menu.add_command(label="Checklist-RC",command=chkmain)
        self.file_menu.add_separator()
        self.file_menu.add_command(label="Quitter", command=self.root.quit)
        # Création du menu en cascade Info
        self.info_menu = Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="Info", menu=self.info_menu)
        self.info_menu.add_command(label="Aide", command=self.aide)
        self.info_menu.add_separator()
        self.info_menu.add_command(label="A propos", command=self.a_propos)
    

    def ouvrir_dossier(self):
        """ cette fonction permet d'ouvrir un dossier"""
        # obtention du lien du fichier :
        dossier = filedialog.askdirectory(title="ouvrir un dossier", initialdir="D:/Temporaire/")
        if dossier:
            logging.info(f"Dossier sélectionné : {dossier}")
            messagebox.showinfo("Dossier sélectionné", f"Dossier sélectionné : {dossier}")
        else:
            logging.warning("Aucun dossier sélectionné")
            messagebox.showwarning("Aucun dossier sélectionné", "Aucun dossier sélectionné")

    def aide(self):
        """ cette fonction permet d'afficher l'aide"""
        messagebox.showinfo("Aide", "Cette application permet de préparer les données pour le projet.")

    def a_propos(self):
        """ cette fonction permet d'afficher les informations sur l'application"""
        messagebox.showinfo("A propos", "Application de préparation de données\nVersion 1.0\nDéveloppée par Rolland\nMl°: 0359")


    

if __name__ == "__main__":
    MainApp()