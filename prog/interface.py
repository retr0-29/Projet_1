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
def dessine_grille(p, selection=None):   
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

            if aspect != VIDE:
                texte(x + TAILLE //2, y + TAILLE //2, aspect, ancrage= 'center')
           
    if selection is not None:
        colonne, ligne = selection
        x = colonne * TAILLE
        y = ligne * TAILLE
        rectangle(x, y, x + TAILLE, y + TAILLE, couleur='#20283A', epaisseur=5)
    
    x1 = 20
    y1 = TAILLE * p.ligne + 20
    x2 = 180
    y2 = y1 + 60
    btn_retour_grille = {
        "rect": (x1, y1, x2, y2),
        "texte": "retour"}
    bouton(btn_retour_grille)
    
    mise_a_jour()

    return btn_retour_grille

# Rassemble les different ecran dans un dictionnaire pour alleger le code
ECRANS = {
    'menu': dessine_menu,
    'choix': dessine_choix,
    'joueurs': dessine_joueurs,
    'grille': dessine_grille
}

def afficher_ecran(ecran, p=None, selection=None, numero=None, total=None, couleurs_disponibles=None, nom=""):
    if ecran == 'grille':
        return ECRANS[ecran](p, selection)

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
                            btn_retour_grille = afficher_ecran(ecran, p, selection)

                        if ecran == 'joueurs':
                            afficher_ecran(ecran, numero=numero_joueur, total=n, couleurs_disponibles=couleurs_dispo, nom=nom)
                        break

        elif ecran == 'grille':
            if dans_rect(x, y, btn_retour_grille):
                ecran = 'menu'
                afficher_ecran(ecran)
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
                                    print("tout les joueur on placé leurs cases.")

                    selection = (colonne, ligne)
                    btn_retour_grille = afficher_ecran(ecran, p, selection)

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

            if lettre == 'c':
                p.placer_aspect(colonne, ligne, CHAT)
            elif lettre == 's':
                p.placer_aspect(colonne, ligne, SOURIS)
            elif lettre == 'v':
                p.placer_aspect(colonne, ligne, VIDE)

            btn_retour_grille = afficher_ecran(
                ecran, p, selection
            )

    mise_a_jour()

ferme_fenetre()
