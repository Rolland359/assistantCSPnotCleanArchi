import pyautogui as pyg
import time
import pyperclip
from PIL import Image
import pytesseract
from tkinter import messagebox
import customtkinter as ctk

# --- Configuration et variables globales ---
# Indiquer manuellement le chemin de tesseract.exe
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# --- Fonctions utilitaires ---
def trouver_fenetre(titre: str):
    """
    Trouve une fenêtre par son titre et retourne l'objet fenêtre PyAutoGUI.
    """
    for w in pyg.getAllWindows():
        if titre.lower() in w.title.lower():
            return w
    return None

def capturer_et_lire_les_chiffres(x, y, largeur, hauteur):
    """
    Capture une zone d'écran et en extrait les chiffres.
    Retourne la valeur entière ou None en cas d'échec.
    """
    try:
        # La capture d'écran est rapide, time.sleep(1) est inutile ici.
        screenshot = pyg.screenshot(region=(x, y, largeur, hauteur))
        
        # Le paramètre 'config' est utilisé pour se concentrer sur les chiffres.
        text_from_image = pytesseract.image_to_string(screenshot, config='--psm 6 outputbase digits')
        
        # Nettoyer et valider le texte extrait.
        text = text_from_image.strip().replace("\n", "")
        if text:
            try:
                # Convertir le résultat en nombre entier.
                resultat = round(float(text), 0)
                return int(resultat)
            except ValueError:
                print(f"Erreur: Impossible de convertir '{text}' en nombre.")
                return None
        else:
            print("Avertissement: Aucun chiffre n'a été trouvé dans la zone capturée.")
            return None
    except Exception as e:
        print(f"Une erreur est survenue lors de l'OCR: {e}")
        return None

# --- Logique principale ---
def ouvrir_un_dossier(nom_du_fenetre, nombre_de_clics):
    """
    Automatise l'ouverture d'un dossier et la lecture d'une surface.
    """
    window_pm = trouver_fenetre(nom_du_fenetre)
    if not window_pm:
        print(f"Erreur: La fenêtre '{nom_du_fenetre}' n'a pas été trouvée.")
        return
    
    window_pm.activate()
    time.sleep(1) # Attendre l'activation de la fenêtre.
    
    # Cliquer sur l'icône pour ouvrir un dossier.
    # Les coordonnées sont fixes, donc potentiellement peu fiables.
    pyg.moveTo(x=window_pm.left + 60, y=window_pm.top + 100)
    pyg.click()
    
    # Naviguer jusqu'au dossier. Utiliser press() est plus sûr que keyDown().
    pyg.press("down", presses=nombre_de_clics + 2, interval=0.1)
    pyg.press("enter")
    
    # Attendre que la fenêtre 'Fiche Bâtiment' s'ouvre.
    # C'est une opération critique qui nécessite une attente.
    time.sleep(3) 

    # Se placer sur la fenêtre "Fiche Bâtiment".
    window_Fiche_bat = trouver_fenetre("Fiche Bâtiment")
    if not window_Fiche_bat:
        print("Erreur: La fenêtre 'Fiche Bâtiment' n'a pas été trouvée.")
        return
    
    window_Fiche_bat.activate()
    time.sleep(1)

    # Coordonnées pour l'OCR, relatives à la fenêtre.
    gauche = window_Fiche_bat.left + 595
    haut = window_Fiche_bat.top + 185
    largeur = 120
    hauteur = 20

    surface = capturer_et_lire_les_chiffres(gauche, haut, largeur, hauteur)
    
    # Récupérer le contenu du presse-papier après le hotkey.
    pyg.hotkey("ctrl", "c")
    time.sleep(0.5) # Laisser du temps pour que la copie se fasse.
    nom_batiment = pyperclip.paste()
    
    if surface is not None:
        messagebox.showinfo(title="Surface calculée", message=f"-BMT_NAME : {nom_batiment} \n-Surface : {surface}")
        # Copier la surface dans le presse-papier si le calcul est réussi.
        pyperclip.copy(str(surface))
    else:
        messagebox.showerror(title="Erreur", message=f"Impossible de calculer la surface pour le bâtiment {nom_batiment}.")

    pyg.press("escape")

# --- Interface utilisateur ---
def lancer_automation():
    # Définissez ici le nombre de clics 'down' nécessaires pour atteindre le bon dossier.
    nombre_de_clics = 1 
    ouvrir_un_dossier("InSitu 9.07c", nombre_de_clics)

if __name__ == "__main__":
    ctk.set_appearance_mode("Dark")
    ctk.set_default_color_theme("blue")
    
    root = ctk.CTk()
    root.title("InSitu 9.07c Automation")
    root.geometry("250x60")
    
    Button_surface = ctk.CTkButton(root, text="Lancer", command=lancer_automation)
    Button_surface.pack(fill="both", expand=True, padx=2, pady=2)
    
    root.mainloop()