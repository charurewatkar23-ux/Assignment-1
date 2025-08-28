import numpy as np
import matplotlib.pyplot as plt
h = 6.6260e-34  
c = 3e8    
k = 1.38e-23   
T = 6000       # in kelvin     
v1 = np.linspace(1e12, 1e15,500)  # in Hz
B1=(2*(v1**2)*k*T) / (c**2)  # rayleigh-jeans law
B2=(2 * h *( v1**3)) / ((c**2) * (np.exp((h * v1) / (k * T)) - 1)) # planck's law
B3=(2*h*(v1**3)) / ((c**2) * (np.exp((h * v1) / (k * T)))) # wein's law
plt.figure()
plt.loglog(v1, B1, "Blue")
plt.loglog(v1, B2, "Red")
plt.loglog(v1, B3, "Green")
plt.xlabel("Frequency (Hz)")
plt.ylabel("B_v(T)")
plt.title("Blackbody Spectral for T=6000K")
plt.grid(True)
plt.show()


