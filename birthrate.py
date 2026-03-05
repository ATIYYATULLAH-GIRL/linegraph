import matplotlib.pyplot as plt
import numpy as np

x=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
y=[12,15,11,9,1,9,21]
y2=[17,5,2,11,1,8,29]

plt.plot(x,y,"g",linestyle="dotted",marker="*",label="July",linewidth=3)
plt.plot(x,y2,"b",linestyle="dashed",marker="*",label="August",linewidth=3)
plt.title("Birth Rate")
plt.legend()
plt.show()


x1=np.arange(1,10,1)
y1=(6*2)+x+1
plt.plot(x1,y1,"r",linestyle="dashed",marker="g",label="(6*2)+x+1",linewidth=3)
plt.legend()
plt.show()