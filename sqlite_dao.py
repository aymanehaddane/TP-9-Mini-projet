import sqlite3
from modeles import Produit, Client


class SqliteDAO:
    def __init__(self, fichier="boutique.db"):
        self.fichier = fichier
        self.connexion = None

    def connecter(self):
        try:
            self.connexion = sqlite3.connect(self.fichier)
            self.creer_tables()
            print("Connexion à SQLite réussie.")
            return True
        except sqlite3.Error as e:
            print("Erreur : impossible d'accéder à la base SQLite :", e)
            return False

    def creer_tables(self):
        curseur = self.connexion.cursor()
        curseur.execute("""
            CREATE TABLE IF NOT EXISTS produit (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                prix REAL NOT NULL
            )
        """)
        curseur.execute("""
            CREATE TABLE IF NOT EXISTS client (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
        """)
        self.connexion.commit()

    def ajouter_produit(self, produit):
        try:
            curseur = self.connexion.cursor()
            curseur.execute(
                "INSERT INTO produit (nom, prix) VALUES (?, ?)",
                (produit.nom, produit.prix)
            )
            self.connexion.commit()
            produit.id = curseur.lastrowid
            return True
        except sqlite3.Error as e:
            print("Erreur lors de l'ajout du produit :", e)
            return False

    def ajouter_client(self, client):
        try:
            curseur = self.connexion.cursor()
            curseur.execute(
                "INSERT INTO client (nom, email) VALUES (?, ?)",
                (client.nom, client.email)
            )
            self.connexion.commit()
            client.id = curseur.lastrowid
            return True
        except sqlite3.Error as e:
            print("Erreur lors de l'ajout du client :", e)
            return False

    def lister_produits(self):
        produits = []
        try:
            curseur = self.connexion.cursor()
            curseur.execute("SELECT id, nom, prix FROM produit")
            for ligne in curseur.fetchall():
                produits.append(Produit(ligne[0], ligne[1], ligne[2]))
        except sqlite3.Error as e:
            print("Erreur lors de la lecture des produits :", e)
        return produits

    def lister_clients(self):
        clients = []
        try:
            curseur = self.connexion.cursor()
            curseur.execute("SELECT id, nom, email FROM client")
            for ligne in curseur.fetchall():
                clients.append(Client(ligne[0], ligne[1], ligne[2]))
        except sqlite3.Error as e:
            print("Erreur lors de la lecture des clients :", e)
        return clients

    def rechercher_client_par_email(self, email):
        try:
            curseur = self.connexion.cursor()
            curseur.execute(
                "SELECT id, nom, email FROM client WHERE email = ?",
                (email,)
            )
            ligne = curseur.fetchone()
            if ligne is None:
                return None
            return Client(ligne[0], ligne[1], ligne[2])
        except sqlite3.Error as e:
            print("Erreur lors de la recherche du client :", e)
            return None

    def modifier_prix_produit(self, id_produit, nouveau_prix):
        try:
            curseur = self.connexion.cursor()
            curseur.execute(
                "UPDATE produit SET prix = ? WHERE id = ?",
                (nouveau_prix, id_produit)
            )
            self.connexion.commit()
            return curseur.rowcount > 0
        except sqlite3.Error as e:
            print("Erreur lors de la modification du prix :", e)
            return False

    def fermer(self):
        if self.connexion is not None:
            self.connexion.close()
