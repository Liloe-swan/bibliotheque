import sqlite3

#... (execution de la requete)
#initialisation de la base de donnees

def initialiser_base():
    #creer/ouvrir le fichier de base de données
    connexion = sqlite3.connect('library.db')


    #creer un curseur(l'outil qui execute les requetes)
    curseur = connexion.cursor()
    curseur.execute('''
        CREATE TABLE IF NOT EXISTS livres(
            id      INTEGER  PRIMARY KEY AUTOINCREMENT,
            titre   TEXT  NOT NULL,
            auteur  TEXT NOT NULL, 
            annee   INTEGER )
''')
    
    connexion.commit()

    #toujours fermer la cinnexion a la fin 
    connexion.close()
    print("base de donneses")

# ajouter un livre    
def ajouter_livres(titre, auteur, annee):
    connexion = sqlite3.connect('library.db')

    curseur = connexion.cursor()
    curseur.execute(''' 
        INSERT INTO livres(titre, auteur, annee)
        VALUES(?, ?, ?)

''', (titre, auteur, annee))
    connexion.commit()
    connexion.close()
    print("livre ajoute")


# recuperer les livres
def afficher_livres():
    connexion = sqlite3.connect('library.db')
    curseur = connexion.cursor()

    #executer la requete SELECT
    curseur.execute('SELECT * FROM livres')

    # recuperer Tous les resultats
    livres = curseur.fetchall()

    connexion.close 
    #retourner la liste des livres 
    return livres

def supprimer_livres(livre_id):
    connexion = sqlite3.connect('library.db')
    curseur = connexion.cursor()

    curseur.execute(
        'DELETE FROM livres WHERE id = ?',
        (livre_id,))

    
    connexion.commit()
    connexion.close()
    print(f"livre{livre_id} supprimé")




