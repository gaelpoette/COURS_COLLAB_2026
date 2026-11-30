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

list_of_species,reactants_of_reaction,h,nu = lecture_reactions(list_reac)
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


print("\nles listes de réactifs (h) pour chaque reaction")
print(h)
print("les coefficients stoechiométriques (nu) pour chaque reaction")
print(nu)

print("\n\n on est censé avoir : \n\n")
print("les listes de rÃ©actifs (h) pour chaque reaction\n{0: ['e^-', 'Ar'], 1: ['B', 'C'], 2: ['e^-', 'B']}\nles coefficients stoechiomÃ©triques (nu) pour chaque reaction\n{0: {'e^-': -1.0, 'Ar': -1.0, 'B': 1.0, 'C': 1.0, 'K': 0.0, 'L': 0.0}, 1: {'e^-': 0.0, 'Ar': 1.0, 'B': -1.0, 'C': -1.0, 'K': 1.0, 'L': 1.0}, 2: {'e^-': -1.0, 'Ar': 0.0, 'B': -1.0, 'C': 1.0, 'K': 0.0,'L': 0.0}}")