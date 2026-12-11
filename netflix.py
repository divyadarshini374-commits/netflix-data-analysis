import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("netflix_titles.csv")
print("Rows, columns:", df.shape)

df["country"] = df["country"].fillna("Unknown")
df["director"] = df["director"].fillna("Unknown")
df = df.dropna(subset=["date_added"])
df["year_added"] = pd.to_datetime(df["date_added"].str.strip(), errors="coerce").dt.year

df["type"].value_counts().plot(kind="bar", title="Movies vs TV Shows on Netflix")
plt.ylabel("Number of titles")
plt.tight_layout()
plt.savefig("chart1_movies_vs_shows.png")
plt.show()

known = df[df["country"] != "Unknown"]
known["country"].value_counts().head(10).sort_values().plot(kind="barh", title="Top 10 Countries on Netflix")
plt.xlabel("Number of titles")
plt.tight_layout()
plt.savefig("chart2_countries.png")
plt.show()

df["year_added"].value_counts().sort_index().plot(kind="line", marker="o", title="Titles Added to Netflix Per Year")
plt.ylabel("Number of titles")
plt.tight_layout()
plt.savefig("chart3_per_year.png")
plt.show()

genres = df["listed_in"].str.split(", ").explode()
genres.value_counts().head(10).sort_values().plot(kind="barh", title="Top 10 Genres on Netflix")
plt.xlabel("Number of titles")
plt.tight_layout()
plt.savefig("chart4_genres.png")
plt.show()

print(df["type"].value_counts())
print(known["country"].value_counts().head(3))
print(genres.value_counts().head(3))