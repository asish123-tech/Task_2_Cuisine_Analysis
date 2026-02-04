import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("dataset/Dataset.csv")

print("Dataset loaded successfully")
print("Total restaurants:", len(df))
print("Columns:", df.columns.tolist())

# Drop rows where cuisine information is missing
df = df.dropna(subset=['Cuisines'])

# Split multiple cuisines into separate rows
df['Cuisines'] = df['Cuisines'].str.split(', ')
df_exploded = df.explode('Cuisines')

print("After splitting cuisines:")
print("Total cuisine entries:", len(df_exploded))
print("Unique cuisines:", df_exploded['Cuisines'].nunique())

# Count top 10 cuisines
top_cuisines = df_exploded['Cuisines'].value_counts().head(10)

print("\nTop 10 most popular cuisines:")
print(top_cuisines)

# Plot top 10 cuisines
plt.figure()
top_cuisines.plot(kind='bar')
plt.title('Top 10 Most Popular Cuisines')
plt.xlabel('Cuisine')
plt.ylabel('Number of Restaurants')
plt.xticks(rotation=45)
plt.tight_layout()

# Save the plot
plt.savefig("output/top_10_cuisines.png")
plt.show()
print("Plot saved as 'output/top_10_cuisines.png'")
