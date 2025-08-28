import numpy as np
import matplotlib.pyplot as plt
No=1000
tau1=5
tau2=10
t=np.linspace(0,20,21)
N1=No*np.exp(-t/tau1)
N2=No*np.exp(-t/tau2)
plt.plot(t,N1)
plt.plot(t,N2)
plt.xlabel("Time")
plt.ylabel("Number of nuclei")
plt.title("Radioactive decay")
plt.show()
plt.xlabel("log of Time")
plt.ylabel("log of Number of nuclei")
plt.title("Radioactive decay in log scale")
plt.loglog(t,N1)
plt.loglog(t,N2)
plt.show()