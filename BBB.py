import numpy as np
import matplotlib.pyplot as plt
h = 6.6260e-34  
c = 3e8    
k = 1.38e-23   
T=int(input("Enter the temperature in kelvin: "))
v1=int(input("Enter the frequency in Hz:"))  # in Hz
B1=(2 * h *( v1**3)) / ((c**2) * (np.exp((h * v1) / (k * T)) - 1))
#v2 = np.linspace(1e12, 1e18, 500)  # in Hz
#B2=(2 * h * v2**3) / (c**2) / (np.exp(h * v2 / (k * T)) - 1)
print (T,v1)
print ("The value of B_v(T) is:",B1)



