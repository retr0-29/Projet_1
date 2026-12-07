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
    rectangle(x1, y1, x2, y2, remplissage="#8B6DFF", epaisseur=2)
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

#fonction qui dessine la grille
def dessine_grille(p, selection=None):   
    efface_tout()
    redimensionne_fenetre(TAILLE * p.colonne, TAILLE * p.ligne + 200)
    for ligne in range(p.ligne):
        for colonne in range(p.colonne):
            x = colonne * TAILLE
            y = ligne * TAILLE
            rectangle(x, y, x + TAILLE, y + TAILLE, remplissage=COULEUR_FLTK[p.couleur_de(colonne, ligne)])
           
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

cree_fenetre(LARGEUR, HAUTEUR)
ecran = 'menu'
dessine_menu()
selection = None

while True:
    ev = donne_ev()
    if type_ev(ev) == "Quitte":
        break

    if type_ev(ev) == "ClicGauche":
        x, y = abscisse(ev), ordonnee(ev)

        if ecran == 'menu':
            if dans_rect(x, y, BTN_EDITER):
                ecran = 'choix'
                dessine_choix()
            elif dans_rect(x, y, BTN_QUITTER):
                break

        elif ecran == 'choix':
            if dans_rect(x, y, BTN_RETOUR):
                ecran = 'menu'
                dessine_menu()
            else:
                for n, btn  in BTN_N.items():
                    if dans_rect(x, y, btn):
                        p = Plateau(n, n)
                        p.charger(n)
                        selection = None
                        ecran = 'grille'
                        btn_retour_grille = dessine_grille(p, selection)

        elif ecran == 'grille':
            
            if dans_rect(x, y, btn_retour_grille):
                ecran = 'menu'
                dessine_menu()
            else:
                colonne, ligne = x // TAILLE, y // TAILLE
                if p.dans_grille(colonne, ligne):
                    selection = (colonne, ligne)
                    btn_retour_grille = dessine_grille(p, selection)
    mise_a_jour()
ferme_fenetre()
