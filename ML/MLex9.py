import matplotlib.pyplot as plt

# Define the dataset
data = [3, 7, 8, 5, 12, 14, 21, 13, 18]

# Draw the box-and-whisker plot
plt.boxplot(data)

# Set title and labels
plt.title("Box-and-Whisker Plot")
plt.ylabel("Values")

# Display the plot
plt.show()
