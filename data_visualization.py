
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("cleaned_books_dataset.csv")

# Bar Chart
plt.figure(figsize=(12, 6))
plt.bar(df["Title"], df["Price"])

plt.title("Book Price Analysis")
plt.xlabel("Book Titles")
plt.ylabel("Price (£)")
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()

# Histogram
plt.figure(figsize=(8, 5))
plt.hist(df["Price"], bins=5)

plt.title("Book Price Distribution")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")
plt.show()
