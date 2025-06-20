"""
Il est important de renommer le nom de la feuille de votre google sheet en
/sheet1/. Si vous voulez conserver le nom de votre feuille, vous devez faire une modification
dans le fichier readSheet.py et suivre les étapes dans la ligne 5. En plus de cela, il faut
partager le mail du service account avec le fichier qui veut être lu

"""

from readSheet import readSheet
nom_fichier_sheet = input ("Veuillez entrer le nom de votre fichier sheet : ").strip()

contacts = readSheet(nom_fichier_sheet)

# Affichage de la liste des contacts
print("Voici les contacts extraits de la feuille :\n")
for contact in contacts:
    print(contact)