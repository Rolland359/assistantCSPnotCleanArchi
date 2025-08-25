#conding "utf-8"

from tkinter import *
import customtkinter as ctk
import threading
import os
import ImageLoad as iml
from logic.surface_bmt_useCase import calculer_surface
from tkinter import filedialog

#création du fenetre principale

class SurfaceUi(ctk.CTkFrame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        #self.pack(fill="both", expand=True)

        self.link_var = StringVar()
        self.status_var = StringVar(value="Rien pour l'instant ...")
        self.nb_var = StringVar(value="0")
        self.bmt_name_var = StringVar(value="#")
        self.bmt_surface_var = StringVar(value="0")

        self.create_widgets()

    def create_widgets(self):
        frame_input = ctk.CTkFrame(self.master)
        frame_input.pack(anchor="w")

        ctk.CTkLabel(frame_input, text="Lien BMT").grid(row=0, column=0,sticky="w", padx=5, pady=2)

        self.entry_link = ctk.CTkEntry(frame_input, textvariable=self.link_var, width=245)
        self.entry_link.grid(row=1, column=0, pady=(0,5), padx=(5,5))

        self.button_link = ctk.CTkButton(frame_input, text="BMT", image=iml.folder_icon, width=50, height=20, command=self.changer_lien)
        self.button_link.grid(row=1, column=1, pady=(0,5), padx=(0,5))

        self.button_surface = ctk.CTkButton(frame_input, text="M2.", image=iml.surface_icon, width=50, height=20, command=lambda:calculer_surface(self.entry_link.get(), self.bmt_name_var, self.bmt_surface_var, self))
        self.button_surface.grid(row=1, column=2, pady=(0,5), padx=(0,5))

        #creation de label pour contenir l'information du BMT et son surface:
        self.frame_surface = ctk.CTkFrame(self.master)
        self.frame_surface.pack(fill="x", padx=2, pady=(5,0))

        ctk.CTkLabel(self.frame_surface, text="NOM :").grid(row=0, column=0, padx=5, sticky="w")
        self.bmt_name = ctk.CTkLabel(self.frame_surface, textvariable=self.bmt_name_var)
        self.bmt_name.grid(row=0, column=1, padx=5, sticky="w")

        ctk.CTkLabel(self.frame_surface, text="Surface :").grid(row=1, column=0, padx=5, sticky="w")
        self.bmt_surface = ctk.CTkLabel(self.frame_surface, textvariable=self.bmt_surface_var)
        self.bmt_surface.grid(row=1, column=1, padx=5, sticky="w")

        #création d'un state_frame
        self.frame_stat = ctk.CTkFrame(self.master)
        self.frame_stat.pack(fill="x",pady=5, padx=2)

            # label pour le changement d'etat en general:
        self.label_state = ctk.CTkLabel(self.frame_stat, textvariable = self.status_var)
        self.label_state.pack(side="left", padx=2)

            # label pour le nombre de BMT restant:
        self.label_number = ctk.CTkLabel(self.frame_stat, textvariable = self.nb_var)
        self.label_number.pack(side="right", padx=5)
        

    def changer_lien(self):
        lien = filedialog.askdirectory(title="Ouvrir le lien du BMT")
        self.link_var.set(value=lien)
        self.status_var.set(value="Lien mis à jour ...")
        self.nb_var.set(value=f"{self.compter_bmt((lien))} bmt")

        self.frame_stat.update()
    
    def compter_bmt(self, lien):
        count = 0
        for elm in os.listdir(lien):
            if elm.endswith(".bmt"):
                count += 1
        return count

    def calcul_surface(self):
        calculer_surface(self.entry_link.get(), self.bmt_name_var, self.bmt_surface_var )
        self.frame_surface.update()
        self.nb_var.set(value=f"{self.compter_bmt((self.link_var.get()))} bmt")
if __name__ == '__main__':

    root = ctk.CTk()
    root.title("Surface BMT")
    root.geometry("400x160")

    SurfaceUi(root)


    root.mainloop()

