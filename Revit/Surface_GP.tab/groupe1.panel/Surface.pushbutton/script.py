# coding: utf-8
__title__ = """ Surface """
__doc__ = """ Calculs des surfaces de pièces """

import clr
clr.AddReference('RevitAPI')
clr.AddReference('RevitServices')
clr.AddReference('System.Windows.Forms')
from Autodesk.Revit.DB import *
from RevitServices.Persistence import DocumentManager
from System.Windows.Forms import MessageBox
import System.Windows.Forms

# Récupérer le document actif
doc = __revit__.ActiveUIDocument.Document

# Vérifier si le document est valide
if doc is None:
    raise Exception("Le document Revit actif n'a pas pu être récupéré.")


# Récupérer toutes les pièces dans le document
collector = FilteredElementCollector(doc).OfCategory(BuiltInCategory.OST_Rooms).WhereElementIsNotElementType()

# Calculer la somme des surfaces des pièces
total_surface = 0.0
for room in collector:
    if isinstance(room, SpatialElement):
        total_surface += room.Area

# Convertir la surface totale en mètres carrés (si nécessaire)
total_surface_m2 = total_surface * 0.092903  # Conversion de pieds carrés en mètres carrés
arrondi = str(round(total_surface_m2)).replace(".0","")
System.Windows.Forms.Clipboard.SetText(arrondi)

MessageBox.Show("La surface totale des pièces est de {:.2f} m²".format(total_surface_m2), "Surface Totale")