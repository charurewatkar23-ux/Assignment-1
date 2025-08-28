import matplotlib.pyplot as plt
v=60/60  #to convert it from km/hr to km/min
dist=[]
time=[]
for i in range (1,120,10):
 d=v*i
 dist.append(d)
 time.append(i)
plt.plot(time,dist)
plt.xlabel("time in minutes")
plt.ylabel("distance in km")
plt.show()
