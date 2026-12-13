# ============================================
# GESTION DES ETUDIANTS
# PARTIES 1, 2, 3, 4 ET 5
# ============================================

# PARTIE 3 ET 5 : Dictionnaire et liste
etudiants = []

# PARTIE 4 : Tuple des filieres existantes
filieres = ("GELO", "SRT", "DevWeb")


# Afficher les filieres disponibles
def afficher_filieres():
    print("\n===== FILIERES DISPONIBLES =====")
    for filiere in filieres:
        print("-", filiere)

    print("Nombre total de filieres :", len(filieres))


# PARTIE 1, 3, 4 ET 5 : Ajouter un etudiant
def ajouter_etudiant():
    print("\n===== AJOUTER UN ETUDIANT =====")

    matricule = input("Matricule : ").strip()

    # Verification du matricule
    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            print("Erreur : ce matricule existe deja !")
            return

    nom = input("Nom : ").strip()
    prenom = input("Prenom : ").strip()

    # Conversion et verification de l'age
    try:
        age = int(input("Age : "))

        if age < 16:
            print("Erreur : l'age doit etre superieur ou egal a 16 ans.")
            return

    except ValueError:
        print("Erreur : veuillez saisir un age valide.")
        return

    filiere = input("Filiere : ").strip()

    # Verification des champs obligatoires
    if not matricule or not nom or not prenom or not filiere:
        print("Erreur : tous les champs sont obligatoires.")
        return

    # Verification de la filiere avec le tuple
    if filiere not in filieres:
        print("Erreur : filiere non disponible !")
        afficher_filieres()
        return

    # PARTIE 3 : Creation du dictionnaire
    etudiant = {
        "matricule": matricule,
        "nom": nom,
        "prenom": prenom,
        "age": age,
        "filiere": filiere
    }

    # PARTIE 5 : Ajout dans la liste
    etudiants.append(etudiant)

    print("\nEtudiant enregistre avec succes !")

    # Resume des informations
    afficher_un_etudiant(etudiant)


# Afficher les informations d'un etudiant
def afficher_un_etudiant(etudiant):
    print("\n===== INFORMATIONS DE L'ETUDIANT =====")
    print("Matricule :", etudiant["matricule"])
    print("Nom       :", etudiant["nom"])
    print("Prenom    :", etudiant["prenom"])
    print("Age       :", etudiant["age"], "ans")
    print("Filiere   :", etudiant["filiere"])


# PARTIE 5 : Afficher tous les etudiants
def afficher_etudiants():
    print("\n===== LISTE DES ETUDIANTS =====")

    if len(etudiants) == 0:
        print("Aucun etudiant enregistre.")
    else:
        for etudiant in etudiants:
            afficher_un_etudiant(etudiant)

        print("\nNombre total d'etudiants :", len(etudiants))


# PARTIE 5 : Rechercher par matricule
def rechercher_etudiant():
    matricule = input("\nMatricule a rechercher : ").strip()

    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            print("Etudiant trouve !")
            afficher_un_etudiant(etudiant)
            return

    print("Aucun etudiant trouve.")


# PARTIE 5 : Afficher un etudiant par son indice
def afficher_par_indice():
    try:
        indice = int(input("\nEntrez l'indice de l'etudiant : "))

        if 0 <= indice < len(etudiants):
            afficher_un_etudiant(etudiants[indice])
        else:
            print("Erreur : indice invalide.")

    except ValueError:
        print("Veuillez saisir un nombre entier.")


# PARTIE 5 : Verifier si un etudiant appartient a la liste
def verifier_appartenance():
    matricule = input("\nEntrez le matricule : ").strip()

    appartient = False

    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            appartient = True
            break

    if appartient:
        print("Cet etudiant appartient a la liste.")
    else:
        print("Cet etudiant n'appartient pas a la liste.")


# PARTIE 5 : Trier les etudiants
def trier_etudiants():
    if len(etudiants) == 0:
        print("Aucun etudiant a trier.")
        return

    print("\n===== TRI DES ETUDIANTS =====")
    print("1. Trier par nom")
    print("2. Trier par age")
    print("3. Trier par matricule")

    choix_tri = input("Votre choix : ")

    if choix_tri == "1":
        etudiants.sort(key=lambda e: e["nom"].lower())
    elif choix_tri == "2":
        etudiants.sort(key=lambda e: e["age"])
    elif choix_tri == "3":
        etudiants.sort(key=lambda e: e["matricule"])
    else:
        print("Choix de tri invalide.")
        return

    print("Liste triee avec succes !")
    afficher_etudiants()


# ============================================
# PARTIE 2 : MENU PRINCIPAL
# ============================================

afficher_filieres()

while True:

    print("\n========================================")
    print("        GESTION DES ETUDIANTS")
    print("========================================")
    print("1. Ajouter un etudiant")
    print("2. Afficher les etudiants")
    print("3. Rechercher un etudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un etudiant")
    print("6. Afficher les statistiques")
    print("7. Afficher un etudiant par indice")
    print("8. Verifier l'appartenance d'un etudiant")
    print("9. Trier les etudiants")
    print("10. Quitter")
    print("========================================")

    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_etudiant()

    elif choix == "2":
        afficher_etudiants()

    elif choix == "3":
        rechercher_etudiant()

    elif choix == "4":
        print("La gestion des notes sera developpee plus tard.")

    elif choix == "5":
        print("Les bulletins seront developpes plus tard.")

    elif choix == "6":
        print("Les statistiques seront developpees plus tard.")

    elif choix == "7":
        afficher_par_indice()

    elif choix == "8":
        verifier_appartenance()

    elif choix == "9":
        trier_etudiants()

    elif choix == "10":
        print("Merci d'avoir utilise notre application !")
        break

    else:
        print("Choix invalide ! Veuillez choisir entre 1 et 10.")
