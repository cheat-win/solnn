import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#  NumPy 
marks = np.array([78, 85, 92, 88, 76])

print("NumPy Array:")
print(marks)

print("Total Marks:", np.sum(marks))
print("Average Marks:", np.mean(marks))
print("Highest Marks:", np.max(marks))
print("Lowest Marks:", np.min(marks))

#  Pandas 
students = {
    "Name": ["Shreyas", "Sasuke", "Akshat", "Krish", "Raman"],
    "Marks": marks
}

df = pd.DataFrame(students)

print("\nStudent Data using Pandas:")
print(df)

print("\nStatistical Summary:")
print(df.describe())

# Matplotlib 
plt.plot(df["Name"], df["Marks"], marker='o')
plt.title("Student Marks Analysis")
plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.grid(True)
plt.show()