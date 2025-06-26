
"""
Lire les contacts depuis une feuille Google Sheet et les afficher.

Il est important de renommer le nom de la feuille de votre google sheet en
/sheet1/. Si vous voulez conserver le nom de votre feuille, vous devez faire une modification
dans le fichier readSheet.py et suivre les étapes dans la ligne 21. En plus de cela, il faut
partager le mail du service account avec le fichier qui veut être lu

"""

from sheet.readSheet import readSheet
nom_fichier_sheet = input ("Veuillez entrer le nom de votre fichier sheet : ").strip()

contacts = readSheet(nom_fichier_sheet)#cette ligne retourne une liste de dictionnaires
# Chaque dictionnaire représente une ligne de la feuille avec les en-têtes comme clés

if not contacts:
    """
    Vérfier si la liste contacts est vide."""
    print("❌ Aucun contact trouvé dans la feuille.")
    exit()

entetes = list(contacts[0].keys())  # Récupère dynamiquement les entêtes
"""
Contact[0] est le premier contact de la liste. Avec la méthode keys(), 
on récupère les clés de ce dictionnaire.
Elles correspondent aux en-têtes de la feuille. Avec la fonction list(),
on transforme les clés en une liste.
"""
# Affichage de la liste des contacts
print("Voici les contacts extraits de la feuille :\n")
n=1
for contact in contacts:    
    print(f"Contact {n} :")
    """
    contact représente chaque dictionnaire de la liste contacts.
    """   
    for cle in entetes:
        """
        Avec la boucle for, on parcourt chaque clé de l'entête.
        """
        valeur = contact.get(cle, 'Inconnu')
        
        print(f"{cle} : {valeur}")
        
    n += 1
        

    


