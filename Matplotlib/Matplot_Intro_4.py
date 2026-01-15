
import matplotlib.pyplot as plt
import numpy as np


xpoints = (["A","B","C","D"])
ypoints = np.array([3,8,1,10])


plt.pie(ypoints ,labels=xpoints)

plt.show()

