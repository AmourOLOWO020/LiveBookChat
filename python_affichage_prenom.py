#Exercice 1: Afficher un message personnalisé

#Demande de prenom au utilisateur
#prenom = input(" Quel est ton prénom ")
#Afficher le prénom de l'utilisateur à l'écran
#print("Bonjour " + prenom + ", bienvenue dans le monde de python")

#Exercice 2: Calculer la somme de deux nombres

#nbre1 = int(input("Entrer le premier nombre "))
#nbre2 = int(input("Entrer le second nombre "))
#somme = nbre1 + nbre2
#print("La sommme de " , nbre1, "et de " , nbre2, "égal à " , somme)

#Exercice 3: Compter les voyelles dans une phrase

#phrase = input("Entrer une phrase ")
#voyelles = "aeiouAEIOU"
#compteur = 0
#for caractere in phrase:
#    if caractere in voyelles:
#        compteur += 1
#print("La phrase contient ", compteur, "voyelles")

#Exercice 4: Trouver le plus grand nombre parmi 3

#nobre1 = input("Entrer un nombre ")
#nobre2 = input("Entrer un second nombre ")
#nobre3 = input("Entrer le troisième nombre ")
#if nobre1 >= nobre2 and nobre1 >= nobre3:
#    plus_grand = nobre1
#elif nobre2 >= nobre1 and nobre2 >= nobre3:
#    plus_grand = nobre2
#else:
#    plus_grand = nobre3
#print("Le plus grand nombre est ", plus_grand)


#Exercice 5: Créer une fonction pour calculer la factorielle
#Écrire une fonction factorielle(n) qui calcule la factorielle d’un nombre entier n≥0n≥0 (par exemple, 5!=5×4×3×2×1=120 5!=5×4×3×2×1=120). Puis, demandez à l’utilisateur un nombre et affichez sa factorielle.

#def factorielle(n):
#    resultat = 1
#    for i in range(1, n+1):
#        resultat *= i
#    return resultat
#nombre = int(input("Entrez un nombre entier positif : "))
#print("La factorielle de", nombre, "est", factorielle(nombre))

#Exercice 6: Manipuler une liste et afficher les éléments pairs

#Consigne :
#Écrire un programme qui initialise une liste de nombres entiers, puis qui affiche uniquement les nombres pairs de cette liste.
#Objectifs :
#    Manipuler des listes (list)
#    Parcourir une liste avec une boucle for
#    Utiliser les conditions pour filtrer

#nombres = [12, 7, 5, 20, 33, 18, 42, 9]
#print("Nombres pairs dans la liste :")
#for nombre in nombres:
#    if nombre % 2 == 0:
#        print(nombre)

#Exercice 7: Vérifier si un nombre est premier
#Consigne :
#Écrire un programme qui demande un nombre entier à l’utilisateur et qui affiche s’il est premier ou non.
#Objectifs :
#    Utiliser des boucles et conditions imbriquées
#    Manipuler les variables booléennes

#nombre = int(input("Entrez un nombre entier positif : "))
#if nombre < 2:
#    print("Ce nombre n'est pas premier.")
#else:
#    est_premier = True
#    for i in range(2, int(nombre ** 0.5) + 1):
#        if nombre % i == 0:
#            est_premier = False
#            break
#    if est_premier:
#        print(nombre, "est un nombre premier.")
#    else:
#        print(nombre, "n'est pas un nombre premier.")


#Exercice 8: Inverser une liste
#Consigne :
#Écrire un programme qui prend une liste de nombres et affiche la liste inversée.
#Objectifs :
#    Manipuler les listes
#    Utiliser la méthode reverse() ou le slicing

#liste = [1, 2, 3, 4, 5]
# Méthode 1 : utiliser reverse()
#liste.reverse()
#print("Liste inversée :", liste)

# Méthode 2 : utiliser le slicing
#liste = [1, 2, 3, 4, 5]
#liste_inversee = liste[::-1]
#print("Liste inversée :", liste_inversee)


