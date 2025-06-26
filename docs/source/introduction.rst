Introduction
============
Envoyer un même e-mail à plusieurs personnes sans utiliser la *Copie Carbone 
Invisible (CCI)* peut vite devenir fastidieux. **Copier-coller manuellement** un 
message pour chaque destinataire est non seulement répétitif, mais limite aussi 
les possibilités de personnalisation.

*Ce projet permet d’envoyer des e-mails à des contacts de manière distincte, 
en lisant leurs adresses depuis un Google Sheet.*

Cas d'usage : 
    1. envoi personnalisé de mails sans copie cachée (CCI), 
    2. utile pour les entreprises, 
    3. les formations, etc.

Contexte, contraintes, sécurité et outils utilisés 
(Python, Gmail API, Google Sheet API, .env, etc.)

**Objectif du projet**
* Récupérer les données de contact via un Google Form
* Les stocker automatiquement dans un Google Sheet
* Lire les informations du Google Sheet en Python
* Envoyer un e-mail personnalisé à chaque personne
* Possibilité d'ajouter une pièce jointe

À qui s’adresse ce projet ?

.. NOTE:: Cette première version est un peu technique. Il est préférable d’avoir quelques 
    bases en Python. Si vous savez utiliser Python et un terminal, vous êtes déjà prêt !

