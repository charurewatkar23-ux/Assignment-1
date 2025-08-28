import numpy as np
import matplotlib.pyplot as plt
x=np.linspace[0,99,10]
x_min=np.min(x)
x_max=np.max(x)
bin_width=(x_max-x_min)/20
bins=[0,0,0,0,0,0,0,0,0,0]
#bins=np.arange(x_min,x_max,bin_width)
#hist,bins=np.histogram(x,bins=bins)
for i in range(len(x)):
    index=int((x[i]-x_min)/bin_width)
    if index==20:
        index=19
    bins[index]+=1
    plt.plot