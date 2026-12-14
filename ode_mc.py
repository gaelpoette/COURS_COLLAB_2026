#!/usr/bin/python
# -*- coding: iso-8859-1 -*-

from math import *
from string import *
import os
import random

import matplotlib.pyplot as plt
import numpy as np

# Importation des fonctions
from fonctions import *

# Importation des paramètres
from param import *

nreac = len(list_reac)
nsigr = len(list_sigr)


# On fixe la graine 
random.seed(7)

# Initialisation de la liste des temps d'intérêt
Nt = int(temps_final/dt)
temps = []
t = 0.
for it in range(Nt):
    temps.append(t)
    t += dt

print("liste des reactions")
print(list_reac)
if (not(len(list_reac)==len(list_sigr))):
  print("ATTENTION! LA LISTE DES REACTIFS DOIT AVOIR LA MEME TAILLE QUE LA LISTE DES CONSTANTES!")
  exit(1)

# Définition et lecture de la liste des list_of_speciesitions des réactions
list_of_species=[]
reactants_of_reaction = []
h = {}
# lecture_reactions(compos,list_reac,reactants_of_reation)

list_of_species,reactants_of_reaction,h,nu = lecture_reactions(list_reac)

print("liste des especes")
print(list_of_species)

# Conditions initiales en eta codée en dur pour l'instant
eta={}
for c in list_of_species:
    eta[c]=0.
    if c=="Ar" or c=="e^-" or c=='A':
      eta[c] = 1. * vol
conditions_initiales_eta(list_of_species,eta,vol)
	
print("conditions initiales des espèces")
print(eta)

# Solutions analytiques en eta dans le cas A -> B + C
ini_A = eta[list_of_species[0]]
ini_B = eta[list_of_species[1]]
ini_C = eta[list_of_species[2]]

eta_A = [ini_A]
eta_B = [ini_B]
eta_C = [ini_C]

print("\nles listes de réactifs (h) pour chaque reaction")
print(h)
print("les coefficients stoechiométriques (nu) pour chaque reaction")
print(nu)
# Population de particules représentant la condition initiale
PMC = []
for _ in range(Nmc):
    w=1. / Nmc
    eta_nmc = {}
    for c in list_of_species:
        eta_nmc[c] = eta[c]
    pmc = {"weight" : w, "densities" : eta_nmc}
    PMC.append(pmc)

# Entête du fichier
cmd = "\n"+"#temps"+" "
for c in list_of_species:
 cmd += str(c)+" "

it = 0
tps = 0.
cmd += "\n"+str(tps)+" "
for c in list_of_species:
 cmd += str(eta[c]/vol)+" "

print("\n début du calcul")

while tps < temps_final:

  # Solution analytique dans le cas A -> B + C
  if ( tps >= 1.0 ) :
    etaA, etaB, etaC = sol_analytique_unaire(tps, ini_A, ini_B, ini_C, sig_r_0, vol)
    eta_A.append(etaA)
    eta_B.append(etaB)
    eta_C.append(etaC)

  dt = temps[it+1]-temps[it]

  # Initialisation du tableau de tallies
  for c in list_of_species:
      eta[c] = 0.

  for pmc in PMC:
    
      tps_cur = 0.

      while tps_cur < dt:

        # Section efficace totale
        sig = 0.
        for i in range(nreac):
          prod = 1.
          for indice_h in h[i]:
              prod *= pmc["densities"][indice_h]

          exposant = 1
          if len(h[i]) == 1:
              exposant = 0
          volr = vol **exposant
          sig += list_sigr[i] / volr * prod

        # Tirage du temps de la prochaine reaction
        U = random.random()
        tau = 1.e32
        if sig > 0.:
            tau = - log(U) / sig

        # Temps courant updaté
        tps_cur += tau

        # Détermination de l'évenement que la pmc va subir
        if tps_cur > dt:
            # Census
            tps_cur = dt
            for c in list_of_species:
                eta[c] += pmc["densities"][c] * pmc["weight"]

        else:
            # Réaction
            U = random.random()

            reac = nreac-1
            proba = 0.
            for i in range(nreac):
                prod = 1.
                for indice_h in h[i]:
                    prod *= pmc["densities"][indice_h]

                exposant = 1
                if len(h[i]) == 1:
                    exposant = 0
                volr = vol**exposant
                proba += list_sigr[i] / volr * prod

                if U * sig < proba:
                    reac = i
                    break

            for c in list_of_species:
                pmc["densities"][c] += nu[reac][c]

  tps += dt
  cmdt = ""+str(tps)+" "
  for c in list_of_species:
   cmdt += str(eta[c] / vol)+" "
  cmd += "\n"+cmdt

output = open("rez.txt",'w')
output.write(cmd)
output.close()


# Comparaison des résultats à la référence
if os.path.exists("ref.txt"):
    print("Le fichier ref existe.")
    data_ref = np.loadtxt("ref.txt")

title = os.path.basename(os.path.abspath(""))
data = np.loadtxt("rez.txt")
j = 0
for c in list_of_species:
    plt.plot(data[:,0], data[:,j+1], label=c)
    if os.path.exists("ref.txt"):
        plt.plot(data_ref[:,0], data_ref[:,j+1], 'o', label=c+"_ref")
    j = j+1

plt.title(title)
plt.xlabel("time")
plt.ylabel("densities of the species")
plt.grid(True)
plt.legend()
plt.show()


# cmd_gnu = "set sty da l;set grid; set xl 'time'; set yl 'densities of the species'; plot "
# i = 3
# cmd_gnu += "'rez.txt' lt 1 w lp  t '"+str(list_of_species[0])+"'"
# for c in list_of_species:
#    if (c!=list_of_species[0]):
#      cmd_gnu +=",'' u 1:"+str(i)+" lt "+str(i)+" w lp t '"+str(list_of_species[i-2])+"'"
#      i +=1

# cmd_gnu += ";pause -1"
# output = open("gnu.plot",'w')
# output.write(cmd_gnu)
# output.close()

# os.system("gnuplot gnu.plot")
