
liste=[]
etats = []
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
        if mot.lower() in tache.lower():
            print("-",liste)
            trouve = True

    if trouve == False:
        print("Cette tache ne corresond a votre recherche")

def modifier():
    afficher()
    if len(liste) != 0:
        numero=int(input("entrer le numero du tache a modifier:"))
        if numero >= 1 and numero <= len(liste):
            nouveau_titre = input("Entrer le nouveau titre : ")
            if nouveau_titre != "":
                liste[numero - 1] = nouveau_titre
                print("Tache modifiee avec succes")
            else:
                print("Erreur le titre ne doit pas etre vide")
        else:
            print("Numero de tache invalide")

def supprimer():
     afficher()
     if len(liste) != 0:
        numero = int(input("Entrer le numero de la tache a supprimer : "))
        if numero >= 1 and numero <= len(liste):
            confirmation = input("Voulez-vous supprimer cette tache ? (oui/non) : ")
            if confirmation.lower() == "oui":
                liste.pop(numero - 1)
                print("Tache supprimee avec succes")
            else:
                print("Suppression annulee")
        else:
            print("Numero de tache invalide")

def marquer_comme_terminee():
    afficher()
    if len(liste) == 0:
        return

    num = int(input("Donner le numero de la tache : "))

    if num >= 1 and num <= len(liste):
        liste[num - 1] = liste[num - 1] + " (Terminée)"
        print("Tache marquee comme terminee !")
    else:
        print("Numero de tache invalide.")


choix = -1

while choix != 0:

    print(" === GESTION DES TÂCHES ===")
    print("1 - Ajouter une tâche")
    print("2 - Afficher les tâches")
    print("3 - Rechercher une tâche")
    print("4 - modifier une tache")
    print("5 - supprimer une tache")
    print("6- marquer comme terminéé")
    print("0 - Quitter")

    choix = int(input("Votre choix : "))

    if choix == 1:
        ajouter()

    elif choix == 2:
        afficher()

    elif choix == 3:
        rechercher()
    elif choix==4:
        modifier()
    elif choix==5:
        supprimer()
    elif choix==6:

        marquer_comme_terminee()




    elif choix == 0:
        print("Au revoir !")

    else:
        print("Erreur : choix invalide.")
