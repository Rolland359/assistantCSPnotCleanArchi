import pyautogui as pyg
import time

def ouvrir_un_dossier(nom_du_fenetre, nombre):
    window_pm = next((w for w in pyg.getAllWindows() if nom_du_fenetre in w.title), None)
    for x in range(nombre):
        window_pm.activate()
        # presser l'icone pour ouvrir un dossier
        pyg.moveTo(x=window_pm.left+20, y=window_pm.top+100)
        pyg.click()

        #ouvrir le premier dossier
        if x==0:
            for _ in range(2):
                pyg.keyDown("down")
        else:
            print(2+x)
            for _ in range(2+x):
                pyg.keyDown("down")
        pyg.keyDown("return")

        # afficher la fenetre de surface
        window_pm.activate()
        pyg.moveTo(x=window_pm.left+150, y=window_pm.top+60)
        pyg.click()

        pyg.keyDown("M")
        time.sleep(5)

        pyg.keyDown("escape")


if __name__ == "__main__":
    ouvrir_un_dossier(nom_du_fenetre="Espace 9.07c", nombre=5)
    #for window in pyg.getAllWindows():
    #    if "Ouvrir" in window.title:
    #        print(window.quit)
