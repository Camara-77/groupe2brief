import mysql.connector
from mysql.connector import Error


try:
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='Aissatou',
        database='gestion_stock'
    )
    cursor = conn.cursor()
except Error as e:
    print("Erreur de connexion MySQL :", e)
    exit()



def authentification():
    print("===== AUTHENTIFICATION ADMINISTRATEUR =====")
    email = input("Adresse email : ")
    password = input("Mot de passe : ")

    cursor.execute(
        "SELECT role FROM utilisateurs WHERE email=%s AND password=%s",
        (email, password)
    )

    user = cursor.fetchone()

    if user and user[0] == 'ADMIN':
        print("Connexion administrateur réussie ")
        return True
    else:
        print("Accès refusé  (administrateur uniquement)")
        return False



def ajouter_categorie():
    nom = input("Nom de la catégorie : ")
    cursor.execute(
        "INSERT INTO categories (nom_categorie) VALUES (%s)",
        (nom,)
    )
    conn.commit()
    print("Catégorie ajoutée ")



# GESTION DES PRODUITS

def ajouter_produit():
    designation = input("Nom du produit : ")
    prix = float(input("Prix : "))
    quantite = int(input("Quantité initiale : "))
    idcat = int(input("ID catégorie : "))

    en_rupture = quantite == 0

    cursor.execute(
        """
        INSERT INTO produits (designation, prix, quantite, en_rupture, idcategorie)
        VALUES (%s, %s, %s, %s, %s)
        """,
        (designation, prix, quantite, en_rupture, idcat)
    )
    conn.commit()
    print("Produit ajouté ")



def mouvement_stock():
    idprod = int(input("ID produit : "))
    type_mvt = input("ENTREE ou SORTIE : ").upper()
    qte = int(input("Quantité : "))

    cursor.execute(
        "SELECT quantite FROM produits WHERE id=%s",
        (idprod,)
    )
    result = cursor.fetchone()

    if not result:
        print("Produit introuvable ")
        return

    stock = result[0]

    if type_mvt == 'SORTIE' and qte > stock:
        print("Stock insuffisant ")
        return

    if type_mvt not in ('ENTREE', 'SORTIE'):
        print("Type de mouvement invalide ")
        return

    nouvelle_qte = stock + qte if type_mvt == 'ENTREE' else stock - qte
    en_rupture = nouvelle_qte == 0

    cursor.execute(
        "UPDATE produits SET quantite=%s, en_rupture=%s WHERE id=%s",
        (nouvelle_qte, en_rupture, idprod)
    )

    cursor.execute(
        """
        INSERT INTO mouvements (idproduit, quantite, type_mouvement)
        VALUES (%s, %s, %s)
        """,
        (idprod, qte, type_mvt)
    )

    conn.commit()
    print("Mouvement enregistré ")


# AFFICHAGE DES PRODUITS

def afficher_produits():
    cursor.execute("""
        SELECT p.id, p.designation, p.quantite, c.nom_categorie
        FROM produits p
        JOIN categories c ON p.idcategorie = c.id
    """)

    produits = cursor.fetchall()

    for p in produits:
        print(p)



def alerte_stock():
    cursor.execute(
        "SELECT designation, quantite FROM produits WHERE quantite < 5"
    )
    produits = cursor.fetchall()

    if not produits:
        print("Aucune alerte stock ")
    else:
        for p in produits:
            print(" ALERTE :", p)


def menu():
    while True:
        print("\n===== MENU GESTION DE STOCK =====")
        print("1. Ajouter une catégorie")
        print("2. Ajouter un produit")
        print("3. Mouvement de stock (Entrée / Sortie)")
        print("4. Afficher les produits avec catégories")
        print("5. Alerte stock faible")
        print("0. Quitter")

        choix = input("Votre choix : ")

        if choix == '1':
            ajouter_categorie()
        elif choix == '2':
            ajouter_produit()
        elif choix == '3':
            mouvement_stock()
        elif choix == '4':
            afficher_produits()
        elif choix == '5':
            alerte_stock()
        elif choix == '0':
            print("Au revoir ")
            break
        else:
            print("Choix invalide ")



if authentification():
    menu()
else:
    print("Accès refusé")
