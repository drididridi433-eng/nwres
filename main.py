
liste=[]
def ajouter():
    titre=input("titre de la tache :")
    if titre=="":
        print("erreur le titre ne doit pas etre vide")
    else:
        liste.append(titre)
        print("tache ajouté avec succes")
def afficher():
    if len(liste) == 0:
        print("La liste est vide.")
    else:
        for i in range(len(liste)):
            print(i + 1, "-", liste[i])
def rechercher():
    mot = input("Entrer un mot-clé : ")
    trouve = False

    for tache in liste:
        if mot.lower() in liste.lower():
            print("-",liste)
            trouve = True

    if trouve == False:
        print("Cette tache ne corresond a votre recherche")

choix = -1

while choix != 0:

    print(" === GESTION DES TÂCHES ===")
    print("1 - Ajouter une tâche")
    print("2 - Afficher les tâches")
    print("3 - Rechercher une tâche")
    print("0 - Quitter")

    choix = int(input("Votre choix : "))

    if choix == 1:
        ajouter()

    elif choix == 2:
        afficher()

    elif choix == 3:
        rechercher()

    elif choix == 0:
        print("Au revoir !")

    else:
        print("Erreur : choix invalide.")
