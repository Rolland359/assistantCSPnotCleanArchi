import pyautogui as pyg
import time
import pyperclip
from PIL import Image
import pytesseract
import tkinter
import os
import threading

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def trouver_fenetre(titre : str):
    for w in pyg.getAllWindows():
        if titre.lower() in w.title.lower():
            return w
    return None

def capturer_et_lire_les_chiffres(x, y, largeur, hauteur):
    try:
        # 1. Capture d'écran de la zone spécifiée
        screenshot = pyg.screenshot(region=(x, y, largeur, hauteur))
        time.sleep(1)
        # 2. Convertir l'image en texte en utilisant Tesseract
        #print("Analyse de l'image avec OCR...")
        text_from_image = pytesseract.image_to_string(screenshot, config='--psm 6 outputbase digits')

        # 3. Afficher le résultat
        text = text_from_image.strip().replace("\n", "")
        #print(text)
        if text:
            try:
                resultat = round(float(text), 0)
                return int(resultat)
            except ValueError:
                print("Impossible de convertir le texte en nombre :", text)
                return None
        else:
            print("Aucun chiffre n'a été trouvé dans la zone capturée.")
            return None
    except Exception as e:
        print(f"Une erreur est survenue : {e}")
        return None

def ouvrir_un_dossier(nom_du_fenetre, id=0):

    window_pm=trouver_fenetre(nom_du_fenetre)
    if not window_pm:
        return
    
    window_pm.activate()
    # presser l'icone pour ouvrir un dossier
    pyg.moveTo(x=window_pm.left+60, y=window_pm.top+100)
    pyg.click()

    #ouvrir le premier dossier
    pyg.press("down", presses=3, interval=0.1)

    pyg.keyDown("return")

    # afficher la fenetre de surface
    window_pm.activate()
    pyg.moveTo(x=window_pm.left+150, y=window_pm.top+60)
    pyg.click()


    pyg.moveTo(x=window_pm.left+150, y=window_pm.top+90)
    pyg.click()

    # attendre que la fenetre de surface s'affiche
    time.sleep(0.5)


    #copier ce qui est dans le champ d'entrée:
        #se placer dans le champ d'entrée
    window_Fiche_bat = trouver_fenetre("Fiche Bâtiment")
    if not window_Fiche_bat:
        return

    #print("Fenêtre 'fiche bat' trouvée :", window_Fiche_bat.title)
    window_Fiche_bat.activate()

    gauche = window_Fiche_bat.left + 575
    haut = window_Fiche_bat.top + 175
    largeur = 145
    hauteur = 40

    surface = capturer_et_lire_les_chiffres(gauche, haut, largeur, hauteur)
    
    pyg.hotkey("ctrl", "c")
    #affichier ce qu'il y a dans le presse papier:
    root = tkinter.Tk()
    root.withdraw()
    bmt_name = pyperclip.paste()
    pyperclip.copy(surface)

    time.sleep(1)
    pyg.press("escape")

    return bmt_name, surface 
    
def deplacer(lien_base,filtre, destination):
    for elm in os.listdir(lien_base):
        if filtre in elm and elm.endswith(".bmt"):
            os.rename(os.path.join(lien_base, elm), os.path.join(destination, elm))
            print(f"{elm} deplacé vers le dossier fait ... ")

def main(base):
    bmt, surface = ouvrir_un_dossier(nom_du_fenetre="InSitu 9.07c")
    lien_fait = os.path.join(base, "Fait")
    if not os.path.exists(lien_fait):
        try:
            os.mkdir(os.path.join(base, "Fait"))
        except Exception as e:
            print(f"une erreur est surfvenu {e}...")

    deplacer(lien_base=base, filtre=bmt, destination=os.path.join(base, "Fait"))
    print(f"{bmt} : {surface} m²")

    return bmt, surface

def calculer_surface(lien, nom_var, surface_var):
    t = threading.Thread(target=main, args=(lien,))
    t.start()
    t.join()

    nom_var.set(t[0])
    surface_var.set(t[1])

if __name__ == "__main__":
    base_dir = r"C:\Users\0359\Desktop\Temporaire\BMT"
    main(base_dir)
