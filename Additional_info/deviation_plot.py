import matplotlib.pyplot as plt
import numpy as np

# Weights (x-axis)
weights = [1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000, 11000]
# Three datasets of settling times for each weight

settling_times = np.array([
    [10.63, 19.83, 11.82, 21.06, 23.26, 30.28, 31.33, 20.99, 29.31, 35.3, 32.1],   # Dataset 1
    [11, 12.5, 12, 13, 14, 15.5, 17, 18.5, 19.5, 21, 22.5],                       # Dataset 2
    [10, 20, 12, 22, 24, 29, 30, 21, 30, 34, 33]                                 # Dataset 3
])

means = np.mean(settling_times, axis=0)
stds = np.std(settling_times, axis=0)

# Plot
plt.figure(figsize=(10, 6))
plt.errorbar(weights, means, yerr=stds, fmt='-o', capsize=5, label='Mean Settling Time ± SD')

plt.title('Settling Time vs Weight with Error Bars Representing Variability Among Datasets')
plt.xlabel('Weight')
plt.ylabel('Settling Time')
plt.grid(True)
plt.legend()
plt.show()