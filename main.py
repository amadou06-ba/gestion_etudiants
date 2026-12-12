# Liste pour stocker les étudiants
etudiants = []


# Fonction pour ajouter un étudiant
def ajouter_etudiant():
    print("\n===== AJOUTER UN ETUDIANT =====")

    matricule = input("Entrez le matricule : ").strip()

    # Vérification du matricule
    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            print("Erreur : ce matricule existe déjà !")
            return

    nom = input("Entrez le nom : ").strip()
    prenom = input("Entrez le prénom : ").strip()

    # Vérification de l'âge
    try:
        age = int(input("Entrez l'âge : "))

        if age < 16:
            print("Erreur : l'âge doit être supérieur ou égal à 16 ans.")
            return

    except ValueError:
        print("Erreur : veuillez saisir un âge valide.")
        return

    filiere = input("Entrez la filière : ").strip()

    # Vérification des informations obligatoires
    if matricule == "" or nom == "" or prenom == "" or filiere == "":
        print("Erreur : tous les champs sont obligatoires.")
        return

    # Enregistrement de l'étudiant
    etudiant = {
        "matricule": matricule,
        "nom": nom,
        "prenom": prenom,
        "age": age,
        "filiere": filiere
    }

    etudiants.append(etudiant)

    print("\nEtudiant enregistré avec succès !")

    # Résumé des informations
    print("\n===== RESUME DE L'ETUDIANT =====")
    print("Matricule :", etudiant["matricule"])
    print("Nom       :", etudiant["nom"])
    print("Prénom    :", etudiant["prenom"])
    print("Age       :", etudiant["age"], "ans")
    print("Filière   :", etudiant["filiere"])


# Fonction pour afficher les étudiants
def afficher_etudiants():
    print("\n===== LISTE DES ETUDIANTS =====")

    if len(etudiants) == 0:
        print("Aucun étudiant enregistré.")
    else:
        for etudiant in etudiants:
            print("Matricule :", etudiant["matricule"])
            print("Nom       :", etudiant["nom"])
            print("Prénom    :", etudiant["prenom"])
            print("Age       :", etudiant["age"], "ans")
            print("Filière   :", etudiant["filiere"])


# Fonction pour rechercher un étudiant
def rechercher_etudiant():
    print("\n===== RECHERCHER UN ETUDIANT =====")

    matricule = input("Entrez le matricule à rechercher : ").strip()

    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            print("\nEtudiant trouvé !")
            print("Matricule :", etudiant["matricule"])
            print("Nom       :", etudiant["nom"])
            print("Prénom    :", etudiant["prenom"])
            print("Age       :", etudiant["age"], "ans")
            print("Filière   :", etudiant["filiere"])
            return

    print("Aucun étudiant trouvé avec ce matricule."
          
# MENU PRINCIPAL

while True:

    print("       GESTION DES ETUDIANTS")
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    

    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_etudiant()

    elif choix == "2":
        afficher_etudiants()

    elif choix == "3":
        rechercher_etudiant()

    elif choix == "4":
        print("La gestion des notes sera développée dans une prochaine partie.")

    elif choix == "5":
        print("Le bulletin sera développé dans une prochaine partie.")

    elif choix == "6":
        print("Les statistiques seront développées dans une prochaine partie.")

    elif choix == "7":
        print("Merci d'avoir utilisé notre application !")
        break

    else:
        print("Choix invalide ! Veuillez choisir entre 1 et 7.")
