
import matplotlib.pyplot as plt
import numpy as np

# Slop
xpoints = np.array([0,6])
ypoints = np.array([0,250])

plt.plot(xpoints,ypoints)
plt.show()

# Two Co-ordinates
plt.plot(xpoints,ypoints,"o")
plt.show()

# Trend Line
xpoints = np.array([1,2,6,8])
ypoints = np.array([3,8,1,10])

plt.plot(xpoints,ypoints)
plt.show()

# Four co-ordinates
plt.plot(xpoints,ypoints,"o")
plt.show()

