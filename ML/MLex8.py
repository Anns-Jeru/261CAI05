import matplotlib.pyplot as plt

# Define class boundaries and frequencies
bins = [10, 15, 20, 25, 30, 35]
frequency = [5, 6, 9, 8, 2]

# Calculate class midpoints
midpoints = [12.5, 17.5, 22.5, 27.5, 32.5]

# Plot histogram
plt.hist(midpoints, bins=bins, weights=frequency,
         color='skyblue', edgecolor='black')

# Set labels and title
plt.xlabel("Class Interval")
plt.ylabel("Frequency")
plt.title("Histogram of Frequency Distribution")
plt.xticks(bins)
plt.yticks(range(0, 11))

# Display histogram
plt.show()


