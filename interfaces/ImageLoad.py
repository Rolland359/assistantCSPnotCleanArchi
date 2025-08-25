from customtkinter import CTkImage
from PIL import Image, ImageTk
import os
import sys

def absolute_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    
    return os.path.join(base_path, relative_path)


logo_icon = absolute_path("../asset/logo.ico")

folder_icon_img = Image.open(absolute_path("../asset/folder_icon.png"))
folder_icon = CTkImage(folder_icon_img, size=(20,20))

zip_icon_img = Image.open(absolute_path("../asset/zip.png"))
zip_icon = CTkImage(zip_icon_img, size=(20,20))

name_icon_img = Image.open(absolute_path("../asset/written-paper.png"))
name_icon = CTkImage(name_icon_img, size=(20,20))

decorticage_icon_img = Image.open(absolute_path("../asset/decorticage.png"))
decorticage_icon = CTkImage(decorticage_icon_img, size=(20, 20))

setting_icon_img = Image.open(absolute_path("../asset/parametres.png"))
setting_icon = CTkImage(setting_icon_img, size=(20, 20))

surface_icon_impg = Image.open(absolute_path("../asset/surface.png"))
surface_icon = CTkImage(surface_icon_impg, size=(20, 20))

def get_livraison_icon(master=None):
    img = Image.open(absolute_path("../asset/livraison-de-colis.png")).resize((10,10), Image.LANCZOS)
    return ImageTk.PhotoImage(img, master=master)

def get_fichier_icon(master=None):
    img = Image.open(absolute_path("../asset/dossiers.png")).resize((10,10), Image.LANCZOS)
    return ImageTk.PhotoImage(img, master=master)

def get_integration_icon(master=None):
    img = Image.open(absolute_path("../asset/integration.png")).resize((10,10), Image.LANCZOS)
    return ImageTk.PhotoImage(img, master=master)

def get_maj_icon(master=None):
    img = Image.open(absolute_path("../asset/mettre-a-jour.png")).resize((10,10), Image.LANCZOS)
    return ImageTk.PhotoImage(img, master=master)

integration_icon = Image.open(absolute_path("../asset/integration.png"))
integration_icon = CTkImage(integration_icon, size=(20, 20))