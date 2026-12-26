
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("cleaned_books_dataset.csv")

# Total books
print("Total Books:", len(df))

# Average price
print("Average Price:", df["Price"].mean())

# Highest price
print("Highest Price:", df["Price"].max())

# Lowest price
print("Lowest Price:", df["Price"].min())

# Most expensive books
print("\nTop 5 Expensive Books:")
print(df.nlargest(5, "Price"))
