#!/usr/bin/python
# -*- coding: iso-8859-1 -*-
from math import *
import matplotlib.pyplot as plt

def lecture_reactions(compos,list_reac,compos_reac):
    for i in range(len(list_reac)): 
        compos_reac=(list_reac[i].split(' '))
        for j in range(len(compos_reac)):
            if not(compos_reac[j] in compos):
                compos.append(compos_reac[j])
    print("liste des especes")
    print(compos)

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
