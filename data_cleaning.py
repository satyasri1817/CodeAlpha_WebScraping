
import pandas as pd

# Load the dataset
df = pd.read_csv("books_dataset.csv")

# Display first 5 rows
print("Original Dataset:")
print(df.head())

# Check dataset information
print("\nDataset Information:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates()

# Remove missing values
df = df.dropna()

# Remove extra spaces from titles
df["Title"] = df["Title"].str.strip()

# Convert prices into numeric values
df["Price"] = (
    df["Price"]
    .astype(str)
    .str.replace("£", "", regex=False)
    .str.replace("Â", "", regex=False)
    .astype(float)
)

# Save cleaned dataset
df.to_csv("cleaned_books_dataset.csv", index=False)

print("\nCleaned Dataset:")
print(df.head())

print("\nData Cleaning Completed Successfully!")
