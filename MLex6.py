import pandas as pd
import matplotlib.pyplot as plt

# Create dataset
data = {
    "Name": ["Ram", "Ravi", "Priya", "Anu"],
    "Marks": [80, 85, 95, 70]
}

df = pd.DataFrame(data)

# Display dataset
print("Dataset:")
print(df)

# Statistical analysis
print("\nMean Marks:", df["Marks"].mean())
print("Maximum Marks:", df["Marks"].max())
print("Minimum Marks:", df["Marks"].min())

# Create bar graph
plt.bar(df["Name"], df["Marks"])

plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Marks Analysis")

plt.show()

'''
OUTPUT:
Dataset:
    Name  Marks
0    Ram     80
1   Ravi     85
2  Priya     95
3    Anu     70

Mean Marks: 82.5
Maximum Marks: 95
Minimum Marks: 70
'''
