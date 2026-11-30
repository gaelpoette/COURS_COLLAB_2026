#!/usr/bin/python
# -*- coding: iso-8859-1 -*-



# e^-+Ar->B+C ; B + C - > Ar + K ==> [e^- , Ar, B, C,K]  ET [e^- Ar B C ,B C Ar K ]                      
#==> [[e^-,Ar],[B,C]] idéalement avec mm les etas '==> [[[(e^-,eta),(Ar,eta)],[(B,eta),(C,eta)]],[[(B,eta),(Ar,eta)],[(B,eta),(C,eta)]]] '
#Un format de ce genre permettrai notement de ne pas avoir de list_type , unaire,binaire,... serait defini avec la taille de la liste 'reactif'
def lecture_reactions (list_reac) :
    n = len(list_reac)
    composition = []
    list_type = []
    h = {}
    compo_reac = [[] for i in range(n)]
    for i in range(n) :
        split = (list_reac[i].split('->'))
        if (not(len(split) == 2)) :
            print("La reaction ",i," n'est pas au format souhaite : R1 + R2 -> P1 + P2")
            print("format actuelle :",split,"\n\n")
            return [],[]
        reactif = [r.strip() for r in split[0].split('+')] #Les réactifs
        if (len(reactif) == 0) :
            print("Aucun réactif dans la reaction",i)
        else :
            list_type.append(len(reactif))
            h[i] = reactif
        product = [p.strip() for p in split[1].split('+')] #Les produits
        #Séparation des reactifs et produits pour faciliter un changement d'ecriture plus tard 
        for reacts in reactif :
            compo_reac[i].append(reacts)
            if (not(reacts in composition)) :
                composition.append(reacts)
        for prod in product :
            compo_reac[i].append(prod)
            if (not(prod in composition)) :
                composition.append(prod)
    return composition,compo_reac,list_type,h



# def lecture_reactions(compos,list_reac,compos_reac):
#     for i in range(len(list_reac)): 
#         compos_reac=(list_reac[i].split(' '))
#         for j in range(len(compos_reac)):
#             if not(compos_reac[j] in compos):
#                 compos.append(compos_reac[j])