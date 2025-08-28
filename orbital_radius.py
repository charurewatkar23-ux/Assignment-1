import numpy as np
import matplotlib.pyplot as plt
G=6.674*1e-11
M=1.9*1e30
av=1.082*1e11
ae=1.496*1e11
aj=7.785*1e11
c=(4*(np.pi**2)*((1.5*1e11)**3))/((G*M)*((365*24*60*60)**2))
ap=np.array([av/ae,1,aj/ae])
Tp=np.sqrt(c*ap**3)
print(c)
plt.scatter(ap,Tp)
plt.plot(ap,Tp)
plt.text(1.1,1.1, "Earth")
plt.text(0.7,0.6, "Venus")
plt.text(5.2,12.26, "Jupiter")
plt.title("orbital period of planets")
plt.xlabel("Orbital radius in AU")
plt.ylabel("Time period in years")
plt.show()