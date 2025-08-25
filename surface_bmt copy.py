import pyautogui as pyg
import pywinauto
import time

def ouvrir_un_dossier(nom_du_fenetre, nombre):
    for x in range(nombre):
        try:
            app = pywinauto.Desktop(backend="uia").connect(title_re=f".*{nom_du_fenetre}.*")
            window = app.window(title_re=f".*{nom_du_fenetre}.*")

            window.set_focus()
        except:
            pass

def verifier_pywinauto_notepad():
    # Démarrez l'application Bloc-notes
    try:
        app = pywinauto.Application(backend="uia").start("notepad.exe")
    except pywinauto.application.ApplicationNotFoundError:
        print("L'application Bloc-notes n'a pas pu être démarrée.")
        return

    # Connectez-vous à la fenêtre du Bloc-notes
    try:
        window = app.window(title_re=".*Bloc-notes")
        print("Fenêtre du Bloc-notes trouvée avec succès.")

        # Activez la fenêtre
        window.set_focus()

        # Trouvez le champ de texte en utilisant uniquement le control_type
        edit_control = window.child_window(control_type="Edit")
        print("Champ de texte (Edit control) trouvé avec succès.")
        
        # Tapez du texte dans le champ
        edit_control.type_keys("Ceci est un test de pywinauto reussi ! ^a")
        print("Texte tapé avec succès.")
        
        # Fermez l'application
        window.close()
        
        # Si vous voulez fermer sans enregistrer
        try:
            # Gérer la boîte de dialogue "Voulez-vous enregistrer..."
            save_dialog = app.window(title="Bloc-notes")
            # Clic sur le bouton "Ne pas enregistrer"
            save_dialog.child_window(title="Ne pas enregistrer").click()
        except pywinauto.findwindows.ElementNotFoundError:
            # Si le dialogue n'apparaît pas, c'est que le texte n'a pas été modifié.
            pass
            
    except pywinauto.findwindows.ElementNotFoundError as e:
        print(f"Erreur : La fenêtre ou un élément n'a pas été trouvé. Détails : {e}")


if __name__ == "__main__":

    # Exécutez le test
    verifier_pywinauto_notepad()
    #ouvrir_un_dossier(nom_du_fenetre="InSitu 9.07c", nombre=1)

    #for window in pyg.getAllWindows():
    #    if "Ouvrir" in window.title:
    #        print(window.quit)
