import pandas as pd

# Read CSV file
df = pd.read_csv('data.csv')

# Display first rows
print("First 5 rows:")
print(df.head())

# Display last rows
print("\nLast 5 rows:")
print(df.tail())

# Display data types
print("\nData Types:")
print(df.dtypes)

# Summary statistics
print("\nSummary Statistics:")
print(df.describe())

# Mean
print("\nMean:")
print(df.mean(numeric_only=True))

# Median
print("\nMedian:")
print(df.median(numeric_only=True))

# Minimum
print("\nMinimum:")
print(df.min(numeric_only=True))

# Maximum
print("\nMaximum:")
print(df.max(numeric_only=True))

# Count
print("\nCount:")
print(df.count())

# Filter data (Marks greater than 80)
filtered_data = df[df["Marks"] > 80]

print("\nFiltered Students (Marks > 80):")
print(filtered_data)

# Select columns
selected = df[["Name","Marks"]]

print("\nSelected Columns:")
print(selected)

# Save filtered data
filtered_data.to_csv("filtered_data.csv",index=False)

# Save statistics
df.describe().to_csv("summary_statistics.csv")

print("\nProject completed successfully!")