menu ={
        "thiep":1200,
        "yassa":1500,
        "tacos":1000,
        "lasagne":3500,
    }

panier = []



    
        




continuer=True
while continuer:
    print("\n=====menu du programme=====")
    print("1:afficher le menu du jour et ajouter un plat dans le panier et sa quantite")
    print("2:supprimer un plat")
    print("3:afficher le panier")
    print("4:vider le panier")
    print("5:afficher la facture ")
    print("0:quitter")

    choix = input("votre choix : ")
    if choix == "1":
        print("→ Liste des plats...")
        print("thiep:1200")
        print("yassa:1500")
        print("tacos:1000")
        print("lasagne:3500")
    elif choix == "2":
        print("→ suppression d'un plat...")
    elif choix == "3":
        print("→ affichage du panier...")
    elif choix=="4":
        print("→ vider le panier...")
    elif choix=="5":
        print("→ facture...")  
    elif choix == "0":
        continuer = False
        print("Au revoir !")
        break
    else:
        print("Choix invalide. Réessayez.")


        
    
    


