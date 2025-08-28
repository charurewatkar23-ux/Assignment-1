import numpy as np

import matplotlib.pyplot as plt

# Constants
h = 6.62607015e-34  # Planck constant (J*s)
c = 2.99792458e8    # Speed of light (m/s)
k = 1.380649e-23    # Boltzmann constant (J/K)
T = 6000            # Temperature (K)

# Frequency range
v = np.logspace(15, 19, 500)  # Hz

# Planck's law (spectral radiance as a function of frequency)
def B_v(v, T):
    return (2 * h * v**3) / (c**2) / (np.exp(h * v / (k * T)) - 1)

B = B_v(v, T)

plt.figure()
plt.plot(v, B)
plt.xscale('log')
plt.xlabel('Frequency (Hz)')
plt.ylabel(r'$B_v(T)$ (W·m$^{-2}$·Hz$^{-1}$·sr$^{-1}$)')
plt.title('Blackbody Spectral Radiance vs Frequency (T=6000K)')
plt.grid(True)
plt.show()