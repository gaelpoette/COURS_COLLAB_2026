#!/usr/bin/python
# -*- coding: iso-8859-1 -*-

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
        eta[c]=0.
        if c=="Ar" or c=="e^-":
            eta[c] = 1. * vol
    print("conditions initiales des espèces")
    print(eta)