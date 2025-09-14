import matplotlib.pyplot as plt
from scipy.integrate import odeint
import numpy as np


#Création de nos variables
# dictionnaire avec les caractéristiques des 6 voitures
voiture = {
    "v1" : {
        "Masse" : 1760,
        "Accélération" : 5.1,
        "Longueur" :5.28,
        "Largeur" : 1.95,
        "Hauteur":1.35,
        "Cx" : 0.38,
        "Cz" : 0.3,
        "u": 0.1
        },

    "v2" : {
        "Masse" : 1615,
        "Accélération" : 5,
        "Longueur" :4.51,
        "Largeur" : 1.81,
        "Hauteur":1.27,
        "Cx" : 0.29,
        "Cz" : 0.3,
        "u": 0.1
        },

    "v3" : {
        "Masse" : 1498,
        "Accélération" : 5.3,
        "Longueur" :4.72,
        "Largeur" : 1.88,
        "Hauteur":1.30,
        "Cx" : 0.35,
        "Cz" : 0.3,
        "u": 0.1
        },

    "v4" : {
        "Masse" : 1385,
        "Accélération" : 5.2,
        "Longueur" :4.3,
        "Largeur" : 1.75,
        "Hauteur":1.23,
        "Cx" : 0.28,
        "Cz" : 0.3,
        "u": 0.1
        },

    "v5" : {
        "Masse" : 1540,
        "Accélération" : 5.8,
        "Longueur" :4.6,
        "Largeur" : 1.79,
        "Hauteur":1.36,
        "Cx" : 0.34,
        "Cz" : 0.3,
        "u": 0.1
        },

    "v6" : {
        "Masse" : 1600,
        "Accélération" : 5,
        "Longueur" :4.51,
        "Largeur" : 1.81,
        "Hauteur":1.48,
        "Cx" : 0.28,
        "Cz" : 0.3,
        "u": 0.1
        }
    }


# Fonction pour que l utilisateur choisisse quel voiture va parcourir le circuit.

def choix_voiture(voiture):
    voiture_choisie=voiture["v1"]
    principal = int(input("Entrer le voiture_choisie de la voiture: "))
    if principal == 1 :
        voiture_choisie = voiture["v1"]
    elif principal == 2 :
        voiture_choisie = voiture["v2"]
    elif principal == 3:
         voiture_choisie = voiture["v3"]
    elif principal == 4 :
        voiture_choisie = voiture["v4"]
    elif principal == 5 :
        voiture_choisie = voiture["v5"]
    else :
        voiture_choisie = voiture["v6"]
    return voiture_choisie


# on dit le nouveau dictionnaire est stocké dans une varaible
voiture_choisie = choix_voiture(voiture)

S = voiture_choisie["Longueur"] * voiture_choisie["Largeur"]
Sz = voiture_choisie["Hauteur"] * voiture_choisie["Largeur"]

#CREER UNE VARAIBLE POUR LA SURFACE


#Fonctions pour les BOOSTS
def booster(voiture):
    for k,v in voiture.items():
        if "Accélération" in k:
            voiture_choisie["Accélération"]*=1.3
    return voiture

def aile_jupe(voiture):
    global S
    for k,v in voiture.items():
        if "Cx" and "Cz" in k:
            voiture_choisie["Cz"]*=1.1
            voiture_choisie["Cx"]*=1.05
            voiture_choisie["Masse"]+=45
            S += 0.8
            #voiture_choisie["masse"]+=45 IL FAUT AUSSI LA SURFACE
    return voiture_choisie
aile_jupe(voiture)

def bonus_a(voiture_choisie):
    rep1 = input("Voulez-vous les ailes et jupes ? (1 : oui, 0 : non) : ").lower()
    if rep1 == "1" or rep1 == "oui":
        voiture_choisie = aile_jupe(voiture_choisie)
    return voiture_choisie
bonus_a(voiture_choisie)

def bonus_b(voiture_choisie):
    stock = 0
    rep2 = input("Voulez-vous un boost ? (1 : oui, 0 : non) : ").lower()
    if rep2 == "1" or rep2 == "oui":
        stock = int(input("Quelle partie : pente = 1 ; looping = 2 ; arrivee = 3 : "))
    return stock

boost_partie = bonus_b(voiture_choisie)

def pente():

    if boost_partie == 1 :
        booster(voiture_choisie)
    #Déclaration des constantes utile pour l équation de la pente
    𝛼 = 3.7*np.pi/180
    t0 = 0
    tfinal = 100
    𝜌 = 1.19
    g = 9.81
    k = 1/2 * 𝜌 * voiture_choisie['Cx']

    # Déclaration des conditions initiales pour odeint
    S_init = [0,0]#position initiale , vitesse initiale
    t = np.linspace(t0, tfinal, 100)#Vecteur temps, modélise le temps

    # Equation de la pente
    def Equation_pente(S, t):
        return [S[1], 1 / voiture_choisie['Masse'] * (voiture_choisie['Masse'] * g * (-(voiture_choisie['u'] * np.cos(𝛼) )+ np.sin(𝛼)) - k * S[1] ** 2 + voiture_choisie['Masse'] * voiture_choisie['Accélération'])]

    # Resolution de l'équation différentielle pour déterminer S
    #On obtient des solutions pour chaque t[i]
    S=odeint(Equation_pente,S_init,t)
    #boucle while
    i = 0
    """
    # tant que i ne dépasse pas la durée totale de la simulation ET
    # S[i, 0] <=> a dire que S[t[i], 0].
    # Des que la position en fonction du temps aura dépasser 31 alors le while s 'arrete
    Exemple:
    t[0] = 0 s, S[0, 0] = 0 m
    t[1] = 0.01 s, S[1, 0] = 0.2 m
    t[1000] = 10 s, S[1000, 0] = 31.2 m
    Elle a pour but de trouver pour quel i la voiture dépasse 31m
    Le premier if permet de vérifier si la voiture atteind les 31 metres
    Sinon on récupere la vitesse et le temps
    """
    while i < len(t) and (S[i, 0]) < 31 :
        i += 1
    if i >= len(t):
        print(" Il faut augmenter le vecteur temps (t =linespace)")
    else :
        v_f = S[i, 1] #vitesse finale, => indice de la vitesse
        t_f = t[i]#temps finale => indice i par rapport au vecteur vitesse
        print(" A la fin de la pente la voiture a une vitesse de : " + str(round(S[i, 1], 2)), "m/s")
        print(" La voiture a mis " + str(round((t_f), 2)) + " secondes pour arriver en bas")

    #Représentation graphique de la pente
    plt.plot(t, S[:,0], color = "green", lw = 2)
    plt.title("Vitesse de la voiture en bas de la pente")
    plt.xlim(0,8)
    plt.ylim(0,20)
    plt.xlabel("Temps (s)")
    plt.ylabel("Vitesse en m/s")
    plt.show()

    return (v_f,t_f)


#fonction sur le looping
def loop(vf):
    if boost_partie == 2 :
        booster(voiture_choisie)
    global S
    k = 0.5 * 1.19 * voiture_choisie["Cx"] * S
    r = 6
    t0 = 0 # on remet le t a 0
    tmax = 4
    pas = 1000
    t = np.linspace(t0, tmax, pas)# vecteur temps
    vlim = np.sqrt(5 * 9.81 * r - voiture_choisie["Accélération"] * np.pi * r)#vitesse limite théorique #sqrt(g*r*np.sin(180))#np.sqrt(5 * 9.81 * r - voiture_choisie["Accélération"] * np.pi * r)
    vtest = vlim * 2
    R = 0#force normal
    i = 0#index
    print("La voiture doit avoir minimum " + str(round((vlim), 2)) + " m/s pour passer le looping ")
    if vf < 13.6:
        print("La voiture TOMBE du looping et la vitesse initiale est inférieure à : " + str(round(vtest + 0.1, 2)), "m/s")
        exit()  # Arrête le code si la vitesse est insuffisante
    #S2 est initialiser apres(car c est une foncrion)
    def equation_loop(S2, t):
        return (S2[1], (1 / (voiture_choisie["Masse"] * r)) * (voiture_choisie["Masse"] * voiture_choisie["Accélération"] - voiture_choisie["Masse"] * 9.81 * np.sin(S2[0]) - voiture_choisie["Masse"] *
        9.81 * voiture_choisie["u"] * np.cos(S2[0]) * np.sign(S2[1]) - (S2[1] ** 2) * np.sign(S2[1]) * voiture_choisie["u"] * r * voiture_choisie["Masse"] + k * r ** 2))
       # tant que la vitesse de test est sup a celle de test et que la réastion est positive, sinon elle décroche
    while vtest >= vlim and R >= 0 :
        S2_init2 = [0, vtest / r]#commence a la posistion angulaire 0 (en bas)
        S2 = odeint(equation_loop, S2_init2, t)
        #S2_init2 est le vecteur initial : [S2[0],S2[1]] = [position angulaire initiale,vitesse angulaire initiale]
        while R >= 0 and i < pas :#si la réaction est toujours positive and vérifie que les indices reste inf aux solutions
            R = 9.81 * np.cos(S2[i][0]) + r * S2[i][1]**2
            i += 1
        vtest = vtest - 0.1#on décremente pour avoir la vitesse minimal

    if vf >= (vtest + 0.1):
        # verifie si la vitesse est suffisante
        # Continue normalement
        S2_init2 = [0, vf / r]
        S2 = odeint(equation_loop, S2_init2, t)
        R = []
        i = 0
        #le while pour calculer la réaction
        while (i < pas and S2[i][0] < 2 * np.pi):
            R.append(9.81 * np.cos(S2[i][0]) + r * S2[i][1]**2)
            i += 1
        imax = max(i - 1, 0)#cherche l indice i ou la valeur atteind la fin
        vf2 = S2[imax][1] * r  # vitesse finale 2
        tf2 = t[imax]
        print("En sortant du looping la voiture va à " + str(round(vf2, 2)), "m/s")
        print("La voiture a mis " + str(round((tf2), 2)) + " secondes pour passer le looping ")

        t = np.linspace(t0, (tmax - t0) * imax / pas, imax)

        plt.plot(t, S2[0: imax, 1] * r)
        plt.title("Vitesse de la voiture (avec frottements) en fonction du temps ")
        plt.xlabel("temps(s)")
        plt.ylabel("vitesse (m/s)")
        plt.show()
        return (vf2, tf2)
    else:
        print("La vitesse de la voiture n'est pas suffisante pour passer le looping.")
        exit()  # Arrête le code si la vitesse est insuffisante


def saut(vf2):
    global S
    global g
    t0 = 0
    temps_max_e = 0.6#estimation du temps qu on met pour faire le saut
    pas = 1000
    S3_init = [0, 0, vf2, 0]
    t = np.linspace(t0, temps_max_e, pas)
    v_lim_s = np.sqrt(- 9.81 * 9**2 / (2 * (-1)))
    vtest2 = v_lim_s * 2
    v_lim_s = 5
    Sz = voiture_choisie["Hauteur"] * voiture_choisie["Largeur"]
    d = -1
    l = 9
    tps_final_3 = 0

    def equation_saut(S3, t):
        return [S3[2], S3[3], -1.19 / (2 * voiture_choisie["Masse"]) * np.sqrt(S3[2] ** 2 + S3[3] ** 2) * (voiture_choisie["Cx"] * S * S3[2] + voiture_choisie["Cx"] * Sz * S3[3]), -1.19 / (2 * voiture_choisie["Masse"]) * np.sqrt(S3[2] ** 2 + S3[3] ** 2) * (voiture_choisie["Cx"] * S * S3[3] - voiture_choisie["Cz"] * Sz * S3[2]) - 9.81]

    Sortir = False
    while vtest2 >= v_lim_s and not Sortir :
        S3_init2 = [0, 0, vtest2, 0]
        S3 = odeint(equation_saut, S3_init2, t)

        i = 0
        voiturepasseravin = False
        while i < len(t) and not voiturepasseravin :
            if S3[i, 0] >= l and S3[i, 1] >= d :
                voiturepasseravin = True
            i += 1
        if i >= len(t) :
            Sortir = True
        else :
            vtest2 -= 0.1
    print("La voiture passe le ravin SI sa vitesse est superieur à : " + str(round((vtest2), 2)) + "m/s")
    if vf2 >= vtest2:
        # Continue normalement
        S3_init = [0, 0, vf2, 0]
        S3 = odeint(equation_saut, S3_init, t)
        print("La voiture passe le saut ! ")
        i = 0
        while i < len(t) and S3[i, 1] >= d :
            i += 1
        tps_final_3 = t[i]
        perte_vitesse = (1.202 / 2) * (voiture_choisie["Cx"] * S + voiture_choisie["Cz"] * Sz) * vf2**2 / voiture_choisie["Masse"] * temps_max_e
        vf2_saut = vf2 - perte_vitesse
        
        print("La voiture a mis " + str(round((tps_final_3), 2)) + " secondes pour passer le ravin")
        print("La voiture va a " +str(round((vf2_saut), 2))+"m/s")

        plt.plot(S3[:, 0], S3[:, 1])
        plt.title("Position de la voiture en fonction du temps dans le ravin ")
        plt.xlabel("abscisse (m)")
        plt.ylabel("ordonnée (m)")
        plt.show()
        return (vf2_saut, tps_final_3)
    else:
        print("Vitesse INSUFISANT, la voiture est tombée dans le ravin")
        quit()  # Arrête le code si la vitesse est insuffisante




def arrivee(vf2):
    if boost_partie == 3 :
        booster(voiture_choisie)
    S = voiture_choisie["Longueur"] * voiture_choisie["Largeur"]
    k = (1/2) * voiture_choisie["Cx"] * S * 1.19
    t0 = 0
    tmax = 100
    pas = 10000
    t = np.linspace(t0, tmax, pas)
    S4_init = [0, 0]
    D = 10

    #4
    def equation_arrivee(S4, t):
        return [S4[1], 1 / voiture_choisie["Masse"]* (- voiture_choisie["Masse"] * 9.81 * voiture_choisie["u"] - k * S4[1] ** 2 + voiture_choisie["Masse"] * voiture_choisie["Accélération"])]

    S4 = odeint(equation_arrivee, S4_init, t)
    i = 0
    while i < len(t) and S4[i, 0] <= D :
        i += 1
    tps_final_4 = t[i]

    tps_total = var1[1] + var2[1] + var3[1] + tps_final_4
    print("La voiture termine le circuit en " + str(round((tps_total),2)) + " secondes." )
    if tps_total < 8 :
        print("Bon Score ! ")
    else :
        print("Trop lent")
    return vf2




def main():
    #pente()
    mem = pente()
    #loop(mem[0])
    mem1 = loop(mem[0])
    #saut(mem1[0])
    mem2 = saut(mem1[0])
    arrivee(mem2[0])

#main()




var1 = pente()
var2 = loop(var1[0])
var3 = saut(var2[0])
print(var3)
arrivee(var3[0])

