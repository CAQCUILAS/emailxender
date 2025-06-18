import gspread
from oauth2client.service_account import ServiceAccountCredentials

"""
readSheet pemet de lire les données d'un fichier googleSheet. Pour que cela marche il est important
que le nom de la première feuille soit sheet1. Sinon on peut modifier ce nom au niveau
de la ligne 32 en l'adaptatant au nom exact de la feuille sur google sheet"""

def readSheet(nom_fichier_sheet) :
    # Définir la portée d'accès
    """
    Permet de lister des autorisations que 
    mon script demande à Google
    """
    scope = [
        "https://spreadsheets.google.com/feeds",
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive"
    ]

    # Charger les identifiants
    """
    Il faut avoir obtenir un service de compte pour générer
    une clé credentials.json. C'est le moyen de google d'authentifier
    le compte de la personne
    """
    creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
    client = gspread.authorize(creds)

    # Ouvrir la feuille (par son nom)
    spreadsheet = client.open(nom_fichier_sheet)
    worksheet = spreadsheet.sheet1  # première feuille

    # Lire les données
    data = worksheet.get_all_records()
    #print(data)
    return data
