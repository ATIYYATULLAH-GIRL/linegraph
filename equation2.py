import matplotlib.pyplot as plt
import numpy as np

x1=np.arange(1,10,1)
y1=(6*2)+x1+1
plt.plot(x1,y1,"r",linestyle="dashed",marker="^",label="(6*2)+x+1",linewidth=3)
plt.legend()
plt.show()