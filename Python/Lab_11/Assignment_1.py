# Import required libraries
import numpy as np
import matplotlib.pyplot as plt

# Given data points
x = np.array([1, 2, 3, 4])
y = np.array([5, 7, 2, 3])

# Number of data points
n = len(x)

# Calculate slope (m) and intercept (c)
m = (n * np.sum(x * y) - np.sum(x) * np.sum(y)) / (n * np.sum(x**2) - (np.sum(x))**2)
c = (np.sum(y) - m * np.sum(x)) / n

# Display results
print("Slope (m):", m)
print("Intercept (c):", c)

# Predicted y values
y_pred = m * x + c

# Scatter plot + best fit line
plt.scatter(x, y, color='blue', label='Original Points')
plt.plot(x, y_pred, color='red', label=f'y = {m:.2f}x + {c:.2f}')
plt.xlabel('x')
plt.ylabel('y')
plt.title('Best Fit Line')
plt.legend()
plt.grid(True)
plt.show()
