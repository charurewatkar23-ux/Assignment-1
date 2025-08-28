import numpy as np
import matplotlib.pyplot as plt
G=6.6*1e-11
M=1.9*1e30
a=np.linspace(1,100,20)*1e12
r=a/(1.496*1e11)
T=np.sqrt((4*np.pi**2*a**3)/(G*M*365*24*60*60))
plt.loglog(r,T)
plt.title("Keplers third law")
plt.xlabel("Orbital radius in meters")
plt.ylabel("Time period in years")
plt.show()