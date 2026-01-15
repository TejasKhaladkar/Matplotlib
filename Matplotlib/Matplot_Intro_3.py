
import matplotlib.pyplot as plt
import numpy as np


xpoints = np.array(["A","B","C","D"])
ypoints = np.array([3,8,1,10])

plt.title("Array Table")
plt.xlabel("x points")
plt.ylabel("y points")

plt.bar(xpoints,ypoints)

plt.show()

