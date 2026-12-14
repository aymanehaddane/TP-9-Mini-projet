import mysql.connector
from modeles import Produit, Client


class MysqlDAO:
    def __init__(self, host="localhost", user="root", password="", base="boutique"):
        self.host = host
        self.user = user
        self.password = password
        self.base = base
        self.connexion = None

    def connecter(self):
        try:
            self.connexion = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password
            )
            curseur = self.connexion.cursor()
            curseur.execute(f"CREATE DATABASE IF NOT EXISTS {self.base}")
            curseur.execute(f"USE {self.base}")
            self.creer_tables()
            print("Connexion à MySQL réussie.")
            return True
        except mysql.connector.Error as e:
            print("Erreur : impossible d'accéder à la base MySQL :", e)
            return False

    def creer_tables(self):
        curseur = self.connexion.cursor()
        curseur.execute("""
            CREATE TABLE IF NOT EXISTS produit (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nom VARCHAR(100) NOT NULL,
                prix DECIMAL(10, 2) NOT NULL
            )
        """)
        curseur.execute("""
            CREATE TABLE IF NOT EXISTS client (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nom VARCHAR(100) NOT NULL,
                email VARCHAR(100) NOT NULL UNIQUE
            )
        """)
        self.connexion.commit()

    def ajouter_produit(self, produit):
        try:
            curseur = self.connexion.cursor()
            curseur.execute(
                "INSERT INTO produit (nom, prix) VALUES (%s, %s)",
                (produit.nom, produit.prix)
            )
            self.connexion.commit()
            produit.id = curseur.lastrowid
            return True
        except mysql.connector.Error as e:
            print("Erreur lors de l'ajout du produit :", e)
            return False

    def ajouter_client(self, client):
        try:
            curseur = self.connexion.cursor()
            curseur.execute(
                "INSERT INTO client (nom, email) VALUES (%s, %s)",
                (client.nom, client.email)
            )
            self.connexion.commit()
            client.id = curseur.lastrowid
            return True
        except mysql.connector.Error as e:
            print("Erreur lors de l'ajout du client :", e)
            return False

    def lister_produits(self):
        produits = []
        try:
            curseur = self.connexion.cursor()
            curseur.execute("SELECT id, nom, prix FROM produit")
            for ligne in curseur.fetchall():
                produits.append(Produit(ligne[0], ligne[1], float(ligne[2])))
        except mysql.connector.Error as e:
            print("Erreur lors de la lecture des produits :", e)
        return produits

    def lister_clients(self):
        clients = []
        try:
            curseur = self.connexion.cursor()
            curseur.execute("SELECT id, nom, email FROM client")
            for ligne in curseur.fetchall():
                clients.append(Client(ligne[0], ligne[1], ligne[2]))
        except mysql.connector.Error as e:
            print("Erreur lors de la lecture des clients :", e)
        return clients

    def rechercher_client_par_email(self, email):
        try:
            curseur = self.connexion.cursor()
            curseur.execute(
                "SELECT id, nom, email FROM client WHERE email = %s",
                (email,)
            )
            ligne = curseur.fetchone()
            if ligne is None:
                return None
            return Client(ligne[0], ligne[1], ligne[2])
        except mysql.connector.Error as e:
            print("Erreur lors de la recherche du client :", e)
            return None

    def modifier_prix_produit(self, id_produit, nouveau_prix):
        try:
            curseur = self.connexion.cursor()
            curseur.execute(
                "UPDATE produit SET prix = %s WHERE id = %s",
                (nouveau_prix, id_produit)
            )
            self.connexion.commit()
            return curseur.rowcount > 0
        except mysql.connector.Error as e:
            print("Erreur lors de la modification du prix :", e)
            return False

    def fermer(self):
        if self.connexion is not None and self.connexion.is_connected():
            self.connexion.close()
