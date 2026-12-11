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

def cree_boutons_couleurs(couleurs_disponibles):
    boutons = {}

    largeur = 180
    hauteur = 60
    espace = 20

    colonnes = 3
    largeur_totale = colonnes * largeur + (colonnes - 1) * espace
    marge = (LARGEUR - largeur_totale) // 2

    for i, couleur in enumerate(couleurs_disponibles):
        ligne = i // colonnes
        colonne = i % colonnes

        x1 = marge + colonne * (largeur + espace)
        y1 = 350 + ligne * (hauteur + espace)
        x2 = x1 + largeur
        y2 = y1 + hauteur

        boutons[couleur] = {
            "rect": (x1, y1, x2, y2),
            "texte": couleur,
            "couleur": COULEUR_FLTK[couleur]
        }

    return boutons

def dessine_joueurs(numero, total, couleurs_disponibles, nom):
    efface_tout()
    x1 = 20
    y1 = 720
    x2 = 180
    y2 = 780
    redimensionne_fenetre(LARGEUR, HAUTEUR)
    texte(300, 100, "EDITEUR de grille", ancrage="center", taille=32)
    texte(332, 150, f"Joueur {numero}/{total}", ancrage="center", taille=32)
    texte(364, 190, f"Nom du joueur : ", ancrage="center", taille=32)
    rectangle(200, 220, 600, 280, remplissage="#8B6DFF", epaisseur=2)
    texte(220, 250, nom, ancrage="w", taille=20)

    boutons = cree_boutons_couleurs(couleurs_disponibles)

    for btn in boutons.values():
        bouton(btn)


    btn_retour_joueurs = {
        "rect": (x1, y1, x2, y2),
        "texte": "Retour"
    }

    bouton(btn_retour_joueurs)
    mise_a_jour()

#fonction qui dessine la grille
def dessine_grille(p, selection=None, joueur=None, phase=None, vie=None):   
    efface_tout()
    redimensionne_fenetre(TAILLE * p.colonne, TAILLE * p.ligne + 200)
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
                    texte(x + TAILLE //2, y + TAILLE //2, aspect.upper(), ancrage= 'center', taille= 18)

            elif aspect != VIDE:
                texte(x + TAILLE //2, y + TAILLE //2, aspect.upper(), ancrage= 'center', taille=18)
           
    if selection is not None:
        colonne, ligne = selection
        x = colonne * TAILLE
        y = ligne * TAILLE
        rectangle(x, y, x + TAILLE, y + TAILLE, couleur='#20283A', epaisseur=5)
    
    if joueur is not None:
        texte(400, TAILLE * p.ligne + 50, f"Tour de : {joueur['nom']}", ancrage= 'center', taille= 20)

    if phase == 'couleurs':
        texte(400, TAILLE * p.ligne + 90, "Placez vos cases...", ancrage= 'center', taille= 16)

    if phase == 'aspects':
        texte(400, TAILLE * p.ligne + 90, "Placer votre chat et votre souris...", ancrage= 'center', taille= 16)

    if phase == 'terminee':
        texte(400, TAILLE * p.ligne + 90, "Terminé.", ancrage= 'center', taille= 16)
    
    if phase == 'victoire':
        texte(400, TAILLE * p.ligne + 90, "Vous avez gagné.", ancrage='center', taille=20)

    if phase == 'perdue':
        texte(400, TAILLE * p.ligne + 90, "Plus de vies restantes.",  ancrage='center', taille=20)
    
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
        "texte": "retour"}
    bouton(btn_retour_grille)

    btn_lancer_grille = {
    "rect": (TAILLE * p.colonne - 200, TAILLE * p.ligne + 20, TAILLE * p.colonne - 20, TAILLE * p.ligne + 80),
    "texte": "Lancer le défi"}

    if phase == 'terminee':
        bouton(btn_lancer_grille)
    
    mise_a_jour()

    return btn_retour_grille, btn_lancer_grille, btn_chat, btn_souris, btn_vide

# Rassemble les different ecran dans un dictionnaire pour alleger le code
ECRANS = {
    'menu': dessine_menu,
    'choix': dessine_choix,
    'joueurs': dessine_joueurs,
    'grille': dessine_grille
}

def afficher_ecran(ecran, p=None, selection=None, numero=None, total=None, couleurs_disponibles=None, nom="", joueur=None, phase=None, vie=None):
    if ecran == 'grille':
        return ECRANS[ecran](p, selection, joueur, phase, vie)

    elif ecran == 'joueurs':
        ECRANS[ecran](numero, total, couleurs_disponibles, nom)
    
    else:
        ECRANS[ecran]()

cree_fenetre(LARGEUR, HAUTEUR)
ecran = 'menu'
afficher_ecran(ecran)
selection = None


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
                        p = Plateau(n, n)
                        joueurs = []
                        couleurs_dispo = COULEURS.copy()
                        selection = None
                        numero_joueur = 1
                        nom = ""
                        choix_couleur = False
                        ecran = 'joueurs'

                        afficher_ecran(ecran, numero=numero_joueur, total=n, couleurs_disponibles=couleurs_dispo, nom=nom)
                        break

        elif ecran == 'joueurs':
            if choix_couleur:
                boutons = cree_boutons_couleurs(couleurs_dispo)

                for couleur, btn in boutons.items():
                    if dans_rect(x, y, btn):
                        joueur = {
                            'nom': nom,
                            'couleur': couleur
                        }
                        joueurs.append(joueur)
                        couleurs_dispo.remove(couleur)

                        if numero_joueur < n:
                            numero_joueur += 1
                            nom = ""
                            choix_couleur = False
                        else:
                            joueur_actuel = 0
                            nb_places = 0
                            phase = 'couleurs'
                            ecran = 'grille'
                            selection = None
                            btn_retour_grille, btn_lancer_grille, btn_chat, btn_souris, btn_vide = afficher_ecran(ecran, p, selection, joueur=joueurs[joueur_actuel], phase=phase)

                        if ecran == 'joueurs':
                            afficher_ecran(ecran, numero=numero_joueur, total=n, couleurs_disponibles=couleurs_dispo, nom=nom)
                        break

        elif ecran == 'grille':
            if phase == 'terminee' and dans_rect(x, y, btn_lancer_grille):
                phase = 'jeu'
                selection = None
                vies = 3

                btn_retour_grille, btn_lancer_grille, btn_chat, btn_souris, btn_vide  = afficher_ecran(ecran, p , selection, joueur=None, phase=phase, vie =vies)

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

                        if annonce != contenu:
                            vies -= 1
                            print("Mauvaise réponse.")
                        else: 
                            print('bonne réponse.')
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
                        
                            if vies <= 0:
                                phase = 'perdue'
                            elif nb_chat == n and nb_souris == n:
                                phase = 'victoire'
                    
                            selection = None
                    btn_retour_grille, btn_lancer_grille, btn_chat, btn_souris, btn_vide = afficher_ecran(ecran, p, selection, joueur=None, phase=phase, vie=vies)

            else:
                colonne, ligne = x // TAILLE, y // TAILLE

                if p.dans_grille(colonne, ligne):
                    if phase == 'couleurs':
                        if p.couleur_de(colonne, ligne) is None:

                            couleur = joueurs[joueur_actuel]['couleur']

                            try:
                                p.placer_couleur(colonne, ligne, couleur)
                                nb_places += 1

                            except ValueError:
                                pass

                            if nb_places == n:
                                joueur_actuel += 1
                                nb_places = 0
                             
                                if joueur_actuel == n:
                                    phase = 'aspects'
                                    joueur_actuel = 0
                                    aspects_places = [{CHAT: False, SOURIS: False} for joueur in joueurs]
                                    print("tout les joueur on placé leurs cases.")

                    selection = (colonne, ligne)
                    if joueur_actuel < n:
                        joueur = joueurs[joueur_actuel]
                    else:
                        joueur = None
                    btn_retour_grille, btn_lancer_grille,  btn_chat, btn_souris, btn_vide = afficher_ecran(ecran, p, selection, joueur=joueur, phase=phase)

    elif tev == "Touche":

        if ecran == 'joueurs' and not choix_couleur:
            touche_pressee = touche(ev)

            if touche_pressee == "BackSpace":
                nom = nom[:-1]

            elif touche_pressee == "Return":
                if nom.strip() != "":
                    choix_couleur = True

            elif len(nom) < 15 and len(touche_pressee) == 1:
                nom += touche_pressee

            afficher_ecran(ecran, numero=numero_joueur, total=n, couleurs_disponibles=couleurs_dispo, nom=nom)


        elif ecran == 'grille' and selection is not None and phase == 'aspects':
            colonne, ligne = selection
            lettre = touche(ev).lower()

            couleur_joueur = joueurs[joueur_actuel]['couleur']
            if p.couleur_de(colonne, ligne) != couleur_joueur:
                print("cette case ne vous appartient pas.")

            else:
                if lettre in ('c', 's') and p.aspect_de(colonne, ligne) != VIDE:
                    print("Cette case possède déjà un aspect.")
                elif lettre == 'c':
                    if aspects_places[joueur_actuel][CHAT]:
                        print("Vous avez déjà placé votre chat")
                    else:
                        resultat = p.placer_aspect(colonne, ligne, CHAT)
                        if resultat is None:
                            aspects_places[joueur_actuel][CHAT] = True
                elif lettre == 's':
                    if aspects_places[joueur_actuel][SOURIS]:
                        print("Vous avez déjà placé votre souris")
                    else:
                        resultat = p.placer_aspect(colonne, ligne, SOURIS)
                        if resultat is None:
                            aspects_places[joueur_actuel][SOURIS] = True
                
                elif lettre == 'v':
                    aspect_actuel = p.aspect_de(colonne, ligne)

                    if aspect_actuel != VIDE:

                        if aspect_actuel == CHAT:
                            aspects_places[joueur_actuel][CHAT] = False
                        elif aspect_actuel == SOURIS:
                            aspects_places[joueur_actuel][SOURIS] = False
                    
                        p.placer_aspect(colonne, ligne, VIDE)
            
            if aspects_places[joueur_actuel][CHAT] and aspects_places[joueur_actuel][SOURIS]:
                joueur_actuel += 1

            if joueur_actuel == n:
                print("Les joueurs on tous placé leur chat et leur souris")
                phase = 'terminee'
                joueur = None
                
            else:
                joueur = joueurs[joueur_actuel]

            btn_retour_grille, btn_lancer_grille, btn_chat, btn_souris, btn_vide  = afficher_ecran(ecran, p, selection, joueur=joueur, phase=phase)

    mise_a_jour()
ferme_fenetre()
