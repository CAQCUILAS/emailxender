from emailXender.sendEmail import sendMail

"""
Envoyer des emails à partir des contacts extraits d'une feuille Google Sheet.
Il est important de renommer le nom de la feuille de votre google sheet en
/sheet1/. Si vous voulez conserver le nom de votre feuille, vous devez faire une modification
dans le fichier readSheet.py et suivre les étapes dans la ligne 21. En plus de cela, il faut
partager le mail du service account avec le fichier qui veut être lu

"""

from sheet.readSheet import readSheet
nom_fichier_sheet = input ("Veuillez entrer le nom de votre fichier sheet : ").strip()

#Paramètre du mail
objet_mail = input("Veuillez entrer l'objet du mail : ").strip()
corps_mail = input("Veuillez entrer le corps du mail : ").strip()


contacts = readSheet(nom_fichier_sheet)#cette ligne retourne une liste de dictionnaires
# Chaque dictionnaire représente une ligne de la feuille avec les en-têtes comme clés

if not contacts:
    """
    Vérfier si la liste contacts est vide."""
    print("❌ Aucun contact trouvé dans la feuille.")
    exit()

# Affichage de la liste des contacts
#print("Voici les contacts extraits de la feuille :\n")
for i, contact in enumerate(contacts, start=1):
    """
    Il est possible d'obtenir les informations sur chaque contact
    selon son besoin. Dans le cas du nom, la lgne 39, dans le cas du nom ou du prénom
    la ligne 43 et dans le cas ou il s'agit de client la ligne 45
    """
    #print(f"Contact {i} :", contact)

    email = contact.get("Mail")

    #récupère le nom du contact
    # Si le nom n'est pas trouvé, on utilise "Client" par défaut

    nom = contact.get("Nom", "Client")

    #recupère le prénom du contact ou son nom si le prénom n'est pas trouvé
    #on utilise "Client" par défaut si aucun des deux n'est trouvé
    # nom = contact.get("Nom") or contact.get("Prénom", "Client")
    # récupère le client du contact ou "Client" par défaut
    # client= contact.get("Client", "Client")
    
    if not email:
        print(f"⚠️ Contact {i} ignoré : adresse e-mail absente.")
        continue

    try:
        sendMail(destinataire=email, sujet=objet_mail, corps=corps_mail)
        print(f"✅ Mail envoyé à {nom} : ({email})\n")
    except Exception as e:
        print(f"❌ Erreur pour {nom} : {e}")
        

    


