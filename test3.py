#Exercice 1 : Modéliser une Personne avec une classe
#Objectif :
#    Créer une classe simple avec des attributs d’instance
#    Ajouter une méthode qui affiche des informations
#Consigne :
#    Créez une classe Personne avec les attributs nom et age.
#    Ajoutez une méthode afficher() qui imprime "Nom: <nom>, Age: <age>".
#    Créez une instance et appelez la méthode afficher.
#######
# Corrigé proposé:
#class Personne:
#   def __init__(self, nom, age):
#        self.nom = nom
#        self.age = age
#    def afficher(self):
#       print(f"Nom: {self.nom}, Age: {self.age}")

# Exemple d’utilisation
#p = Personne("Alice", 30)
#p.afficher()

#Exercice 2 : Harnais de méthodes et encapsulation
#Objectif :
#    Définir des méthodes qui modifient des attributs internes
#    Utiliser l’encapsulation légère via des méthodes publiques

#Consigne :
#    Étendez la classe Personne pour inclure un attribut privé _poids (en kg).
#    Ajoutez une méthode definir_poids(p) pour mettre à jour le poids et une méthode obtenir_poids() pour le lire.
#    Ajoutez aussi une méthode presentation() qui affiche Nom, Age et Poids.
#Corrigé proposé:

#class Personne:
#    def __init__(self, nom, age, poids):
#        self.nom = nom
#        self.age = age
#        self._poids = poids  # attribut privé par convention

#    def definer_poids(self, poids):
#        if poids > 0:
#            self._poids = poids
#        else:
#            raise ValueError("Le poids doit être positif")

#    def obtenir_poids(self):
#        return self._poids

#    def presentation(self):
#        print(f"Nom: {self.nom}, Age: {self.age}, Poids: {self._poids} kg")

# Exemple d’utilisation
#personne = Personne("Bob", 25, 70)
#personne.presentation()
#personne.definer_poids(72)
#print("Poids actuel :", personne.obtenir_poids())
#personne.presentation()

#Conseils utiles:
#    Le préfixe _poids indique une convention d’encapsulation (pas une vraie restriction technique en Python, mais signifie “champ privé” au niveau des conventions).
#    Vous pouvez ajouter des validations simples pour garantir que les valeurs restent cohérentes.
