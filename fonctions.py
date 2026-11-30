#!/usr/bin/python
# -*- coding: iso-8859-1 -*-
from math import *
import matplotlib.pyplot as plt

def lecture_reactions (list_reac) :
    n = len(list_reac)
    composition = []
    list_type = []
    h = {}
    products_of_reac = {}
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
        if (len(reactif) == 0) :
            print("Aucun produit dans la reaction",i)
        else :
            products_of_reac[i] = product
        #Séparation des reactifs et produits pour faciliter un changement d'ecriture plus tard 
        for reacts in reactif :
            compo_reac[i].append(reacts)
            if (not(reacts in composition)) :
                composition.append(reacts)
        for prod in product :
            compo_reac[i].append(prod)
            if (not(prod in composition)) :
                composition.append(prod)


    nu={}
    for i in range(len(list_reac)):
        nu[i] = {}
        for reactant_or_product in composition:
            nu[i][reactant_or_product] = 0
        for reactant_or_product in composition:
            if reactant_or_product in h[i] :
                nu[i][reactant_or_product] += -1.
            if reactant_or_product in products_of_reac[i] :
                nu[i][reactant_or_product] += +1.

    print(composition)
    print(compo_reac)
    print(list_type)
    print(h)
    return composition,compo_reac,h,nu

def conditions_initiales_eta(compos,eta,vol):
    for c in compos:
        eta[c] = 0.
        if c=="Ar" or c=="e^-":
            eta[c] = 1. * vol
    print("conditions initiales des espèces")
    print(eta)

def sol_analytique_unaire(t, eta_A0, eta_B0, eta_C0, sigma_0, V1) :     # Solution analytique dans le cas A -> B + C, au temps t
    eta_A = 0.0
    eta_B = 0.0
    eta_C = 0.0

    eta_A = eta_A0 * exp(-(sigma_0/V1) * t)
    eta_B = eta_A0 * (1.0 - exp(-(sigma_0/V1) * t)) + eta_B0
    eta_C = eta_A0 * (1.0 - exp(-(sigma_0/V1) * t)) + eta_C0

    return eta_A, eta_B, eta_C

def affichage_sol(t, solA, solB, solC) :
    plt.plot(t, solA, '-', label="Solution analytique - espèce A")
    plt.plot(t, solB, '-', label="Solution analytique - espèce B")
    plt.plot(t, solC, '--', label="Solution analytique - espèce C")
