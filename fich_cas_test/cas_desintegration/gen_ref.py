import numpy as np

t=np.linspace(0,30,30)
 
ve = np.exp(-t)
vA = 1 - np.exp(-t)
vB = 2- np.exp(-t)
vC = 2- np.exp(-t)

ref = np.array([t,ve, vA, vB, vC]).T

np.savetxt("ref.txt", ref)
