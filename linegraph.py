import matplotlib.pyplot as plt 
import numpy as np 

x=[0,5,10,15,20,25,30]
y1=[10,15,20,20,30,15,0]
y2=[10,12,15,20,12,10,0]

plt.plot(x,y1, linestyle="dotted", marker="^")
plt.plot(x,y2, linestyle="dashed", marker="D")
plt.title("Velocity Time Graph")
plt.xlabel("Velocity m/s")
plt.ylabel("Time(s)")
plt.show()