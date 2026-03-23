import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3

# Load dataset
df = pd.read_csv("spotify_data.csv")

# Data cleaning
df = df.drop_duplicates()
df.fillna(df.mean(numeric_only=True), inplace=True)

# Save cleaned data
df.to_csv("cleaned_spotify_data.csv", index=False)

# SQL connection
conn = sqlite3.connect("spotify.db")
df.to_sql("spotify_data", conn, if_exists="replace", index=False)

# Query example
query = "SELECT * FROM spotify_data WHERE popularity > 80"
result = pd.read_sql(query, conn)
print(result.head())

# Visualization
plt.figure()
sns.scatterplot(x='energy', y='popularity', data=df)
plt.title("Energy vs Popularity")
plt.show()
