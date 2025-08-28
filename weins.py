import numpy as np
import matplotlib.pyplot as plt
h = 6.6260e-34  
c = 3e8    
k = 1.38e-23   
T = 6000       # in kelvin     
v1 = np.linspace(1e14, 1e15,20)  # in Hz
B1=(8* (np.pi)*(v1**2)*k*T) / (c**2) 
print (v1)
plt.figure()
plt.plot(v1, B1)
plt.xlabel("Frequency (Hz)")
plt.ylabel("B_v(T)")
plt.title("Blackbody Spectral for T=6000K")
plt.grid(True)
plt.show()


