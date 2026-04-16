import pandas as pd
import matplotlib.pyplot as plt

# Sample dataset
data = {
    "Student": ["Amogh", "muzammil", "azfar", "abdul", "ashfaq"],
    "Marks": [85, 90, 78, 92, 88]
}

df = pd.DataFrame(data)

# ---------------------------
# Bar Chart
# ---------------------------
plt.figure()
plt.bar(df["Student"], df["Marks"])
plt.title("Student Marks (Bar Chart)")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# ---------------------------
# Pie Chart
# ---------------------------
plt.figure()
plt.pie(df["Marks"], labels=df["Student"], autopct='%1.1f%%')
plt.title("Marks Distribution (Pie Chart)")
plt.show()

# ---------------------------
# Histogram
# ---------------------------
plt.figure()
plt.hist(df["Marks"])
plt.title("Marks Distribution (Histogram)")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()