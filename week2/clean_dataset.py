import pandas as pd

def clean_data(df):
    # Remove duplicate records
    df = df.drop_duplicates()

    # Remove unnecessary spaces
    df["Name"] = df["Name"].str.strip()
    df["City"] = df["City"].str.strip().str.title()

    # Convert invalid age values into missing values
    df["Age"] = pd.to_numeric(df["Age"], errors="coerce")

    # Fill missing values
    df["Age"] = df["Age"].fillna(df["Age"].median())
    df["City"] = df["City"].fillna("Unknown")

    return df

data = pd.read_csv("raw_students.csv")

print("Original Dataset:")
print(data)

print("\nData Types:")
print(data.dtypes)

print("\nMissing Values:")
print(data.isnull().sum())

cleaned_data = clean_data(data)

cleaned_data.to_csv("cleaned_students.csv", index=False)

print("\nCleaned Dataset:")
print(cleaned_data)

print("\nCleaning completed successfully.")