class Salle:
    # Initialise une salle avec son nom et sa capacité
    def __init__(self, nom, capacite):
        self.nom = nom
        self.capacite = capacite

    # Affiche les informations de la salle
    def afficher(self):
        return f"Salle {self.nom} (capacité : {self.capacite} places)"