import matplotlib.pyplot as plt

# Define the dataset
time = [0, 1, 2, 3, 4, 5, 6]
speed = [0, 3, 7, 12, 20, 30, 45.6]

# Draw Line Plot
plt.plot(time, speed, marker='o', color='blue')
plt.xlabel("Elapsed Time")
plt.ylabel("Speed (m/s)")
plt.title("Line Plot of Time vs Speed")
plt.grid(True)
plt.show()

# Draw Bar Chart
plt.bar(time, speed, color='skyblue', edgecolor='black')
plt.xlabel("Elapsed Time")
plt.ylabel("Speed (m/s)")
plt.title("Bar Chart of Time vs Speed")
plt.show()
