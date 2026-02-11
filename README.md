Gestion de Stock – Projet Python & MySQL
Ce projet est un brief donné par le coach sur la gestion de stock.
les fonctionnalités principales sont etablits comme suit

Authentification administrateur
*Seuls les administrateurs peuvent accéder au menu principal. 
    En effet chaque personne voulant     accedé au stock il devra juste mettre son email et sont mot de passe.
*Sécurité simple basée sur email et mot de passe.
*Gestion des catégories
cela va permettre a l'utilisateur d'AJOUTER une categorie

Ajouter de nouvelles catégories de produits.

    Gestion des produits

Ajouter un produit avec sa désignation, son prix, sa quantité initiale et sa catégorie.

    Afficher tous les produits avec leur catégorie.

Mouvements de stock: C'est pour voir les flux

    Enregistrer des entrées ou sorties de stock.

Vérification du stock disponible avant une sortie.

Mise à jour automatique de la quantité et statut « rupture de stock » si nécessaire.

    Alertes stock faible

Signaler automatiquement les produits dont la quantité est inférieure à 5.

Installation et prérequis
    Nous devons dabord avoir un environnement de travail

Installer Python 3.x : https://www.python.org/

Installer MySQL : https://dev.mysql.com/downloads/

Installer le module mysql-connector-python

Ensuite il faut créer la base de données gestion_stock avec les tables suivantes :

utilisateurs (email, password, role)

categories (id, nom_categorie)

produits (id, designation, prix, quantite, en_rupture, idcategorie)

mouvements (id, idproduit, quantite, type_mouvement)