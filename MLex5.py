import pandas as pd
# Create a list of data
data = [
[101, "Amit", 85],
[102, "Priya", 92],
[103, "Rahul", 78],
[104, "Sneha", 88]
]
# Create DataFrame from the list
df = pd.DataFrame(data, columns=["Roll_No", "Name","Marks"])
# Display the DataFrame
print(df)

'''
OUTPUT:
   Roll_No   Name  Marks
0      101   Amit     85
1      102  Priya     92
2      103  Rahul     78
3      104  Sneha     88
'''
