import numpy as np
import statistics as st

# Dataset
data = [10, 20, 20, 30, 40]

# Calculate statistical values
mean = np.mean(data)
median = np.median(data)
mode = st.mode(data)
variance = np.var(data)
std_dev = np.std(data)

# Display results
print("Dataset:", data)
print("Mean:", mean)
print("Median:", median)
print("Mode:", mode)
print("Variance:", variance)
print("Standard Deviation:", round(std_dev, 2))

'''
OUTPUT:
Dataset: [10, 20, 20, 30, 40]
Mean: 24.0
Median: 20.0
Mode: 20
Variance: 104.0
Standard Deviation: 10.2
'''
