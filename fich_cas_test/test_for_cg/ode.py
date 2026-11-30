#!/usr/bin/python
# -*- coding: iso-8859-1 -*-

from math import *
from string import *
import os
import random


# importation des paramètres
from param import *

from fonctions import *


print("liste des reactions")
print(list_reac)
if (not(len(list_reac)==len(list_sigr))):
  print("ATTENTION! LES LISTES DOIVENT AVOIR LA MEME TAILLE!")
  exit(1)

# lecture de la liste des list_of_speciesitions des réactions
list_of_species=[]
reactants_of_reaction = []
list_types = []
h = {}
# lecture_reactions(compos,list_reac,reactants_of_reation)

list_of_species,reactants_of_reaction,list_types,h = lecture_reactions(list_reac)
#Ajouter verif pour stopper le programme si les listes sont vides (un message apparait mais le programme devrait continuer)

print("liste des especes")
print(list_of_species)
print(reactants_of_reaction)
print(list_types)
print(h)

#"conditions initiales en eta codée en dur pour l'instant
eta={}
for c in list_of_species:
    eta[c]=0.
    if c=="Ar" or c=="e^-":
      eta[c] = 1. * vol
	
print("conditions initiales des espèces")
print(eta)

h={}
nu={}

def compute_stochiometry(list_reac, reactants_of_reaction, list_type, h, nu) :
   for i in range(len(list_reac)):
    print("\n num de reaction = "+str(i)+"")
    print(reactants_of_reaction[i])
    # recuperation du vecteur des reactifs
    print("type de reaction: "+list_type[i]+"")
    if list_type[i] == "binaire":
        nb_reactants = 2
    elif list_type[i] == "unaire":
        nb_reactants = 1
    else:
        print("type de reaction non reconnue")
        exit(2)

    h[i] = reactants_of_reaction[i][0:nb_reactants]
    #recuperation des vecteurs de coefficients stoechiométriques pour chaque reactions
    nu[i]={}
    #print list_of_species
    for reactant_or_product in list_of_species:
        nu[i][reactant_or_product] = 0.
        num = 0
        print(reactant_or_product)
        for c in reactants_of_reaction[i]:
            isnum=0
            if list_type[i] == "binaire":
                isnum = (num == 0 or num == 1)
            if list_type[i] == "unaire":
                isnum = (num == 0)

            if c == reactant_or_product and (isnum): #réactions à 2 réactifs
                nu[i][reactant_or_product] += -1.
            if c == reactant_or_product and (not isnum): #réactions à 2 réactifs
                nu[i][reactant_or_product] +=  1.
            else:
                nu[i][reactant_or_product] +=  0.
            num+=1

compute_stochiometry(list_reac, reactants_of_reaction, list_type, h, nu)

print("\nles listes de réactifs (h) pour chaque reaction")
print(h)
print("les coefficients stoechiométriques (nu) pour chaque reaction")
print(nu)

print("\n\n on est censé avoir : \n\n")
print("les listes de rÃ©actifs (h) pour chaque reaction\n{0: ['e^-', 'Ar'], 1: ['B', 'C'], 2: ['e^-', 'B']}\nles coefficients stoechiomÃ©triques (nu) pour chaque reaction\n{0: {'e^-': -1.0, 'Ar': -1.0, 'B': 1.0, 'C': 1.0, 'K': 0.0, 'L': 0.0}, 1: {'e^-': 0.0, 'Ar': 1.0, 'B': -1.0, 'C': -1.0, 'K': 1.0, 'L': 1.0}, 2: {'e^-': -1.0, 'Ar': 0.0, 'B': -1.0, 'C': 1.0, 'K': 0.0,'L': 0.0}}")