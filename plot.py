import os
import numpy as np
import matplotlib.pyplot as plt
from param import *
from fonctions import *


list_of_species=[]
reactants_of_reaction = []
h = {}
# lecture_reactions(compos,list_reac,reactants_of_reation)
list_of_species,reactants_of_reaction,h,nu = lecture_reactions(list_reac)

# Comparaison des résultats à la référence
if os.path.exists("ref.txt"):
    print("Le fichier ref existe.")
    data_ref = np.loadtxt("ref.txt")

# Comparaison des résultats à la référence
if os.path.exists("gen_ref.py"):
    print("generation d'une reference.")
    os.system("python3 gen_ref.py")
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
plt.savefig("fig.pdf", dpi=300)
