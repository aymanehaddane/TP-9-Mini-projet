from modeles import Produit, Client


def choisir_base():
    print("Choisissez la base de données :")
    print("1. SQLite")
    print("2. MySQL")
    choix = input("Votre choix : ")

    if choix == "1":
        from sqlite_dao import SqliteDAO
        return SqliteDAO()

    if choix == "2":
        try:
            from mysql_dao import MysqlDAO
        except ImportError:
            print("Erreur : le module mysql-connector-python n'est pas installé.")
            return None
        return MysqlDAO()

    print("Choix invalide.")
    return None


def afficher_menu():
    print()
    print("========== MENU ==========")
    print("1. Ajouter un produit")
    print("2. Ajouter un client")
    print("3. Lister les produits")
    print("4. Lister les clients")
    print("5. Rechercher un client par email")
    print("6. Modifier le prix d'un produit")
    print("0. Quitter")


def main():
    dao = choisir_base()
    if dao is None:
        return

    if not dao.connecter():
        return

    while True:
        afficher_menu()
        choix = input("Votre choix : ")

        if choix == "1":
            nom = input("Nom du produit : ")
            try:
                prix = float(input("Prix : "))
            except ValueError:
                print("Prix invalide.")
                continue
            produit = Produit(None, nom, prix)
            if dao.ajouter_produit(produit):
                print("Ajouté :", produit)

        elif choix == "2":
            nom = input("Nom du client : ")
            email = input("Email : ")
            client = Client(None, nom, email)
            if dao.ajouter_client(client):
                print("Ajouté :", client)

        elif choix == "3":
            produits = dao.lister_produits()
            if len(produits) == 0:
                print("Aucun produit.")
            for produit in produits:
                print(produit)

        elif choix == "4":
            clients = dao.lister_clients()
            if len(clients) == 0:
                print("Aucun client.")
            for client in clients:
                print(client)

        elif choix == "5":
            email = input("Email du client : ")
            client = dao.rechercher_client_par_email(email)
            if client is None:
                print("Aucun client trouvé avec cet email.")
            else:
                print(client)

        elif choix == "6":
            try:
                id_produit = int(input("Id du produit : "))
                nouveau_prix = float(input("Nouveau prix : "))
            except ValueError:
                print("Valeur invalide.")
                continue
            if dao.modifier_prix_produit(id_produit, nouveau_prix):
                print("Prix modifié avec succès.")
            else:
                print("Aucun produit modifié.")

        elif choix == "0":
            dao.fermer()
            print("Au revoir.")
            break

        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()
