from fltk import *
from classes import*

LARGEUR, HAUTEUR = 800, 800
COULEUR_FLTK = {VERT:'#39D98A', BLEU:'#398BFF', ORANGE:'#FF9F43', ROSE:'#F06BCB', GRIS:'#929BAA', MARRON:'#A66B45', ROUGE:'#FF4D5A'}
TAILLE = 100  # pixel par case

#Bouton de l'interface
BTN_EDITER = {
    "rect": (200, 250, 400, 310),
    "texte": "Éditer un plateau"
}
BTN_QUITTER = {
    "rect": (200, 340, 400, 400),
    "texte": "Quitter"
}
BTN_RETOUR = {
    "rect": (20, 620, 180, 680),
    "texte": "retour"
}


BTN_N = {
    4: {
        "rect": (60, 300, 200, 380),
        "texte": "4"
    },
    5: {
        "rect": (230, 300, 370, 380),
        "texte": "5"
    },
    6: {
        "rect": (400, 300, 540, 380),
        "texte": "6"
    }
}

VIES_INITIALES = 3

# renvoie le bouton touché
def dans_rect(x, y, btn):
    r = btn['rect']          # r = (ax, ay, bx, by)
    return r[0] <= x <= r[2] and r[1] <= y <= r[3]


def bouton(btn):
    x1, y1, x2, y2 = btn["rect"]
    rectangle(x1, y1, x2, y2, btn.get("couleur", "#8B6DFF"), epaisseur=2)
    texte((x1 + x2)//2, (y1 + y2)//2, btn['texte'], ancrage="center", taille=20)


#dessine le menu
def dessine_menu():
    efface_tout()
    redimensionne_fenetre(LARGEUR, HAUTEUR)
    texte(300, 120, "CHATS ET SOURIS", ancrage="center", taille=32)
    bouton(BTN_EDITER)
    bouton(BTN_QUITTER)
    mise_a_jour()

#dessine les choix de grille
def dessine_choix():
    efface_tout()
    texte(300, 120, "Nombre de couleurs ?", ancrage="center", taille=32)
    for btn in BTN_N.values():
        bouton(btn)
    bouton(BTN_RETOUR)
    mise_a_jour()

def dessine_nb_joueurs(nb_joueurs):
    efface_tout()
    redimensionne_fenetre(LARGEUR, HAUTEUR)

    texte(400, 150, "Nombre de joueurs?", ancrage="center", taille=32)
    texte(400, 250, str(nb_joueurs), ancrage="center", taille=40)
    texte(400, 350, "Minimum : 2 joueurs", ancrage="center", taille=20)
    texte(400, 450, "Entrez le nombre puis appuyez sur Entrée", ancrage="center", taille=18)

    bouton(BTN_RETOUR)
    mise_a_jour()

def dessine_joueurs(numero, total, couleurs_disponibles, nom):
    efface_tout()
    redimensionne_fenetre(LARGEUR, HAUTEUR)

    texte(400, 100, "ENREGISTREMENT DES JOUEURS", ancrage="center", taille=28)
    texte(400, 180, f"Joueur {numero}/{total}", ancrage="center", taille=32)
    texte(400, 250, "Nom du joueur :", ancrage="center", taille=24)

    rectangle(200, 300, 600, 360, remplissage="#8B6DFF", epaisseur=2)
    texte(220, 330, nom, ancrage="w", taille=20)

    texte(400, 430, "Appuyez sur Entrée pour valider", ancrage="center", taille=18)

    bouton(BTN_RETOUR)
    mise_a_jour()

#fonction qui dessine la grille
def dessine_grille(p, selection=None, joueur=None, phase=None, vie=None, score=None, scores=None):   
    efface_tout()
    hauteur_bandeau = 200

    if phase in ('victoire', 'perdue') and scores is not None:
        hauteur_bandeau = max(200, 150 + 22 * len(scores))

    redimensionne_fenetre(TAILLE * p.colonne, TAILLE * p.ligne + hauteur_bandeau)

    for ligne in range(p.ligne):
        for colonne in range(p.colonne):
            aspect = p.aspect_de(colonne, ligne)
            x = colonne * TAILLE
            y = ligne * TAILLE
            couleur = p.couleur_de(colonne, ligne)

            if couleur is None:
                couleur = '#D9DDE5'
            else:
                couleur = COULEUR_FLTK[couleur]

            rectangle(x, y, x + TAILLE, y + TAILLE, remplissage= couleur)

            if phase == 'jeu':
                if p.plateau[ligne][colonne][2] is True:
                    texte(x + TAILLE // 2, y + TAILLE // 2, aspect.upper(), ancrage='center', taille=18)
                else:
                    couleurs_jetons = {'vert': '#39D98A','gris': '#929BAA','blanc': '#FFFFFF'}

                    for i, jeton in enumerate(jetons.get((colonne, ligne), [])):
                        x_jeton = x + 8 + i * 22
                        y_jeton = y + TAILLE - 22
                        rectangle(x_jeton, y_jeton, x_jeton + 16, y_jeton + 16,remplissage=couleurs_jetons[jeton], couleur='#20283A')

            elif aspect != VIDE:         
                texte(x + TAILLE // 2, y + TAILLE // 2,  aspect.upper(), ancrage='center', taille=18)
    
    if selection is not None:
        colonne, ligne = selection
        x = colonne * TAILLE
        y = ligne * TAILLE
        rectangle(x, y, x + TAILLE, y + TAILLE, couleur='#20283A', epaisseur=5)
    
    if joueur is not None:
        texte(400, TAILLE * p.ligne + 50, f"Tour de : {joueur['nom']}", ancrage= 'center', taille= 20)

    if phase == 'creation':
        texte(400, TAILLE * p.ligne + 90, "Placer votre chat et votre souris pour chaque couleur...", ancrage= 'center', taille= 16)

    if phase == 'terminee':
        texte(400, TAILLE * p.ligne + 90, "Terminé.", ancrage= 'center', taille= 16)
    
    if phase == 'victoire':
        texte(400, TAILLE * p.ligne + 90, f"Vous avez gagné. Score: {score}", ancrage='center', taille=20)

    if phase == 'perdue':
        texte(400, TAILLE * p.ligne + 90, f"Plus de vies restantes. Score: {score}",  ancrage='center', taille=20)
    
    if phase in ('victoire', 'perdue') and scores is not None:
        for i, points in enumerate(scores):
            texte(400,TAILLE * p.ligne + 125 + i * 22,f"Joueur {i + 1} : {points} points",ancrage='center',taille=16)

    if phase == 'jeu' and vie is not None:
        texte(400, TAILLE * p.ligne + 25, "VIES RESTANTES : " + str(vie), ancrage="center")

    largeur_bouton = 100
    espace = 10
    depart = (TAILLE * p.colonne - (3 * largeur_bouton + 2 * espace)) // 2
    y1 = TAILLE * p.ligne + 60
    y2 = y1 + 55

    btn_chat = {
        "rect": (depart, y1, depart + largeur_bouton, y2),
        "texte": "CHAT"
    }

    btn_souris = {
        "rect": (depart + largeur_bouton + espace, y1, depart + 2 * largeur_bouton + espace, y2),
        "texte": "SOURIS"
    }

    btn_vide = {
        "rect": (depart + 2 * (largeur_bouton + espace), y1, depart + 3 * largeur_bouton + 2 * espace, y2),
        "texte": "VIDE"
    }

    if phase == 'jeu':
        bouton(btn_chat)
        bouton(btn_souris)
        bouton(btn_vide)


    btn_retour_grille = {
        "rect": (20, TAILLE * p.ligne + 20, 180, TAILLE * p.ligne + 80),
        "texte": "retour"
    }
    bouton(btn_retour_grille)

    btn_valider = {
    "rect": (TAILLE * p.colonne - 200, TAILLE * p.ligne + 20, TAILLE * p.colonne - 20, TAILLE * p.ligne + 80),
    "texte": "Valider"
    }

    btn_lancer_grille = {
    "rect": (TAILLE * p.colonne - 200, TAILLE * p.ligne + 20, TAILLE * p.colonne - 20, TAILLE * p.ligne + 80),
    "texte": "Lancer le défi"
    }

    btn_suivant = {
    "rect": (TAILLE * p.colonne - 200, TAILLE * p.ligne + 20, TAILLE * p.colonne - 20, TAILLE * p.ligne + 80),
    "texte": "Joueur suivant"
    }
    if phase == 'terminee':
        bouton(btn_lancer_grille)
    
    if phase in ('victoire', 'perdue'):
        bouton(btn_suivant)

    mise_a_jour()

    return btn_retour_grille, btn_lancer_grille, btn_chat, btn_souris, btn_vide, btn_valider, btn_suivant

# Rassemble les different ecran dans un dictionnaire pour alleger le code
ECRANS = {
    'menu': dessine_menu,
    'choix': dessine_choix,
    'joueurs': dessine_joueurs,
    'grille': dessine_grille,
    'nb_joueurs': dessine_nb_joueurs
}

def afficher_ecran(ecran, p=None, selection=None, numero=None, total=None, couleurs_disponibles=None, nom="", joueur=None, phase=None, vie=None, score=None, scores=None):
    if ecran == 'grille':
        return ECRANS[ecran](p, selection, joueur, phase, vie, score, scores)

    elif ecran == 'joueurs':
        ECRANS[ecran](numero, total, couleurs_disponibles, nom)
    
    else:
        ECRANS[ecran]()

cree_fenetre(LARGEUR, HAUTEUR)
ecran = 'menu'
afficher_ecran(ecran)
selection = None
score = None
jetons = {}

while True:
    ev = donne_ev()
    tev = type_ev(ev)

    if tev == "Quitte":
        break

    if tev == "ClicGauche":
        x, y = abscisse(ev), ordonnee(ev)

        if ecran == 'menu':
            if dans_rect(x, y, BTN_EDITER):
                ecran = 'choix'
                afficher_ecran(ecran)
            elif dans_rect(x, y, BTN_QUITTER):
                break

        elif ecran == 'choix':
            if dans_rect(x, y, BTN_RETOUR):
                ecran = 'menu'
                afficher_ecran(ecran)

            else:
                for n, btn in BTN_N.items():
                    if dans_rect(x, y, btn):
                        nb_couleurs = n
                        saisie_nb_joueurs = "2"
                        ecran = 'nb_joueurs'

                        dessine_nb_joueurs(int(saisie_nb_joueurs))
                        break

        elif ecran == 'grille':
            if phase == 'terminee' and dans_rect(x, y, btn_lancer_grille):
                phase = 'jeu'
                selection = None
                vies = VIES_INITIALES
                btn_retour_grille, btn_lancer_grille, btn_chat, btn_souris, btn_vide, btn_valider, btn_suivant = afficher_ecran(ecran, p, selection, joueur=joueurs[joueur_actuel], phase=phase, vie=vies, score=score)
            
            elif phase in ('victoire', 'perdue') and dans_rect(x, y, btn_suivant):
                joueur_actuel = (joueur_actuel + 1) % nb_joueurs
                p.charger(nb_couleurs)
                phase = 'creation'
                selection = None
                score = None
                jetons.clear()
                

                btn_retour_grille, btn_lancer_grille, btn_chat, btn_souris, btn_vide, btn_valider, btn_suivant = afficher_ecran(ecran, p, selection, joueur=joueurs[joueur_actuel], phase=phase, vie=vies, score=score)

            elif dans_rect(x, y, btn_retour_grille):
                ecran = 'menu'
                afficher_ecran(ecran)
            
            elif phase == 'jeu' and (dans_rect(x, y, btn_chat) or dans_rect(x, y, btn_souris) or dans_rect(x, y, btn_vide)):
                
                if selection is None:
                    print('Sélectionnez une case')

                else:
                    colonne, ligne = selection

                    if p.plateau[ligne][colonne][2] is True:
                        print("Cette case a deja été relevée.")

                    else:
                        if dans_rect(x, y, btn_chat):
                            annonce = CHAT
                        elif dans_rect(x, y, btn_souris):
                            annonce = SOURIS
                        else:
                            annonce = VIDE
                    
                        contenu = p.aspect_de(colonne, ligne)
                        p.changer_statut(colonne, ligne, True)
                        jetons.pop(selection, None)

                        if annonce != contenu:
                            vies -= 1
                            print("Mauvaise réponse.")
                        else:
                            print("Bonne réponse.")
                        nb_chat = 0
                        nb_souris = 0

                        for l in range(p.ligne):
                            for c in range(p.colonne):
                                if p.plateau[l][c][2] is True:
                                    aspect = p.aspect_de(c, l)

                                    if aspect == CHAT:
                                        nb_chat += 1
                                    elif aspect == SOURIS:
                                        nb_souris += 1

                        if nb_chat == nb_couleurs and nb_souris == nb_couleurs:
                            phase = 'victoire'
                            score = vies

                        selection = None

                        if vies <= 0:
                            phase = 'perdue'
                            scores[joueur_actuel] += VIES_INITIALES * (nb_joueurs - 1)
                        
                        elif nb_chat == nb_couleurs and nb_souris == nb_couleurs:
                            phase = 'victoire'
                            for i in range(nb_joueurs):
                                if i != joueur_actuel:
                                    scores[i] += vies

                    btn_retour_grille, btn_lancer_grille, btn_chat, btn_souris, btn_vide, btn_valider, btn_suivant = afficher_ecran(ecran, p, selection, joueur=None, phase=phase, vie=vies, score=score, scores=scores)

            else:
                colonne, ligne = x // TAILLE, y // TAILLE

                if p.dans_grille(colonne, ligne):
                    selection = (colonne, ligne)

                    if joueur_actuel < nb_joueurs:
                        joueur = joueurs[joueur_actuel]

                    else:
                        joueur = None
                    
            btn_retour_grille, btn_lancer_grille, btn_chat, btn_souris, btn_vide, btn_valider, btn_suivant = afficher_ecran(ecran, p, selection, joueur=joueur, phase=phase)

    elif tev == "Touche":
        if ecran == 'nb_joueurs':
            touche_pressee = touche(ev)

            if touche_pressee == "BackSpace":
                saisie_nb_joueurs = saisie_nb_joueurs[:-1]

            elif len(touche_pressee) == 1 and touche_pressee.isdigit():
                if len(saisie_nb_joueurs) < 2:
                    saisie_nb_joueurs += touche_pressee

            elif touche_pressee == "Return":
                if saisie_nb_joueurs.isdigit() and int(saisie_nb_joueurs) >= 2:
                    nb_joueurs = int(saisie_nb_joueurs)
                    p = Plateau(nb_couleurs, nb_couleurs)
                    joueurs = []
                    numero_joueur = 1
                    nom = ""
                    ecran = 'joueurs'

                    afficher_ecran(ecran, numero=numero_joueur, total=nb_joueurs, couleurs_disponibles=[], nom=nom)

            dessine_nb_joueurs(int(saisie_nb_joueurs) if saisie_nb_joueurs else 0)

        elif ecran == 'joueurs':
            touche_pressee = touche(ev)

            if touche_pressee == "BackSpace":
                nom = nom[:-1]

            elif touche_pressee == "Return":
                if nom.strip() != "":
                    joueurs.append({'nom': nom})

                    if numero_joueur < nb_joueurs:
                        numero_joueur += 1
                        nom = ""
                    else:
                        p.charger(nb_couleurs)
                        joueur_actuel = 0
                        scores = [0] * nb_joueurs
                        phase = 'creation'
                        ecran = 'grille'
                        selection = None

                        btn_retour_grille, btn_lancer_grille, btn_chat, btn_souris, btn_vide, btn_valider, btn_suivant = afficher_ecran(ecran, p, selection, joueur=joueurs[joueur_actuel], phase=phase)

            elif len(nom) < 15 and len(touche_pressee) == 1:
                nom += touche_pressee

            if ecran == 'joueurs':
                afficher_ecran(ecran, numero=numero_joueur, total=nb_joueurs, couleurs_disponibles=[], nom=nom)


        elif ecran == 'grille' and selection is not None and phase == 'creation':
            colonne, ligne = selection
            lettre = touche(ev).lower()

            aspect_actuel = p.aspect_de(colonne, ligne)

            if lettre == 'c' or lettre == 's':
                if p.couleur_de(colonne, ligne) is None:
                    print("Cette case est grise.")
                elif aspect_actuel != VIDE:
                    print("Cette case possède déjà un aspect.")
                else:
                    if lettre == 'c':
                        aspect = CHAT
                    else:
                        aspect = SOURIS

                    resultat = p.placer_aspect(colonne, ligne, aspect)

                    if resultat is not None:
                        print(resultat)

            elif lettre == 'v':
                if aspect_actuel != VIDE:
                    p.placer_aspect(colonne, ligne, VIDE)
            
            elif lettre == 'g':
                p.retirer_couleur(colonne, ligne)
            # replace une couleur dans l'editeur
            elif lettre.isdigit() and 1 <= int(lettre) <= nb_couleurs:
                couleurs = []

                for rangee in GRILLES[nb_couleurs]:
                    for couleur in rangee:
                        if couleur not in couleurs:
                            couleurs.append(couleur)

                if p.couleur_de(colonne, ligne) is not None:
                    print("Cette case n'est pas grise.")
                else:
                    couleur = couleurs[int(lettre) - 1]

                    try:
                        p.placer_couleur(colonne, ligne, couleur)
                    except ValueError as erreur:
                        print(erreur)

            nb_chat = 0
            nb_souris = 0

            for l in range(p.ligne):
                for c in range(p.colonne):
                    aspect = p.aspect_de(c, l)

                    if aspect == CHAT:
                        nb_chat += 1
                    elif aspect == SOURIS:
                        nb_souris += 1

            if nb_chat == nb_couleurs and nb_souris == nb_couleurs:
                phase = 'terminee'
                print("Le défi est prêt.")
        
        elif ecran == 'grille' and selection is not None and phase == 'jeu':
            colonne, ligne = selection

            if p.plateau[ligne][colonne][2] is False:
                touche_pressee = touche(ev)

                types_jetons = {
                    "1": "vert",
                    "2": "gris",
                    "3": "blanc"
                }

                if touche_pressee in types_jetons:
                    position = (colonne, ligne)

                    if position not in jetons:
                        jetons[position] = []

                    jeton = types_jetons[touche_pressee]

                    if jeton not in jetons[position]:
                        jetons[position].append(jeton)

            btn_retour_grille, btn_lancer_grille, btn_chat, btn_souris, btn_vide, btn_valider, btn_suivant = afficher_ecran(ecran, p, selection, joueur=joueurs[joueur_actuel], phase=phase, vie= vies, scores=scores)

    mise_a_jour()
ferme_fenetre()
