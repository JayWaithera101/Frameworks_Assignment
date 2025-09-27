# assignment.py - Part 1: Data Loading and Basic Exploration

import pandas as pd

# Step 1: Load a manageable sample of the dataset
cols_to_use = ["title", "abstract", "publish_time", "journal", "authors", "source_x"]
df = pd.read_csv("metadata.csv", usecols=cols_to_use, nrows=10000)

# Step 2: Basic exploration
print("=== Data Dimensions ===")
print("Shape (rows, columns):", df.shape)
print("\n=== Column Names ===")
print(df.columns.tolist())

print("\n=== Data Types ===")
print(df.dtypes)

print("\n=== First 5 Rows ===")
print(df.head())

print("\n=== Missing Values per Column ===")
print(df.isnull().sum())

print("\n=== Basic Statistics (numerical columns only) ===")
print(df.describe())

# Save exploration results to a text file for documentation
with open("data_exploration_summary.txt", "w", encoding="utf-8") as f:
    f.write("=== Data Dimensions ===\n")
    f.write(str(df.shape) + "\n\n")
    
    f.write("=== Column Names ===\n")
    f.write(str(df.columns.tolist()) + "\n\n")
    
    f.write("=== Data Types ===\n")
    f.write(str(df.dtypes) + "\n\n")
    
    f.write("=== First 5 Rows ===\n")
    f.write(str(df.head()) + "\n\n")
    
    f.write("=== Missing Values per Column ===\n")
    f.write(str(df.isnull().sum()) + "\n\n")
    
    f.write("=== Basic Statistics (numerical columns only) ===\n")
    f.write(str(df.describe()) + "\n\n")

print("\nExploration summary also saved to 'data_exploration_summary.txt'")
# assignment.py - Part 2: Data Cleaning and Preparation

import pandas as pd

# Load again (or reuse df from Part 1 if running sequentially)
cols_to_use = ["title", "abstract", "publish_time", "journal", "authors", "source_x"]
df = pd.read_csv("metadata.csv", usecols=cols_to_use, nrows=10000)

# --- Handle Missing Data ---

print("\n=== Missing Values BEFORE Cleaning ===")
print(df.isnull().sum())

# Drop rows where publish_time is missing (since we need it for analysis)
df = df.dropna(subset=["publish_time"])

# Fill missing abstracts with an empty string (so we can still do word counts)
df["abstract"] = df["abstract"].fillna("")

# Fill missing journals and authors with "Unknown"
df["journal"] = df["journal"].fillna("Unknown")
df["authors"] = df["authors"].fillna("Unknown")

print("\n=== Missing Values AFTER Cleaning ===")
print(df.isnull().sum())

# --- Prepare Data for Analysis ---

# Convert publish_time to datetime
df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")

# Extract year from publish_time
df["year"] = df["publish_time"].dt.year

# Create abstract word count column
df["abstract_word_count"] = df["abstract"].apply(lambda x: len(str(x).split()))

# Save cleaned dataset
df.to_csv("metadata_cleaned.csv", index=False)

print("\nData cleaning complete. Cleaned dataset saved as 'metadata_cleaned.csv'.")
print("Columns available now:", df.columns.tolist())
print("\nSample rows after cleaning:")
print(df.head())
# assignment.py - Part 3: Data Analysis and Visualization

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from collections import Counter
import re

# Load the cleaned dataset from Part 2
df = pd.read_csv("metadata_cleaned.csv")

# --- Basic Analysis ---

# 1. Count papers by publication year
year_counts = df["year"].value_counts().sort_index()

# 2. Top journals publishing COVID-19 research
top_journals = df["journal"].value_counts().head(10)

# 3. Most frequent words in titles
# Combine all titles, lowercase them, remove non-alphabetic chars
all_titles = " ".join(df["title"].dropna().astype(str)).lower()
all_titles = re.sub(r"[^a-z\s]", "", all_titles)  # keep only letters and spaces
word_list = all_titles.split()
word_freq = Counter(word_list)
common_words = word_freq.most_common(20)

# 4. Distribution of papers by source
source_counts = df["source_x"].value_counts()

# --- Visualizations ---

# Publications by year
plt.figure(figsize=(10,5))
sns.barplot(x=year_counts.index, y=year_counts.values, color="skyblue")
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Number of Papers")
plt.tight_layout()
plt.savefig("publications_by_year.png")
plt.close()

# Top journals
plt.figure(figsize=(10,6))
sns.barplot(y=top_journals.index, x=top_journals.values, color="salmon")
plt.title("Top 10 Journals by Number of Publications")
plt.xlabel("Number of Papers")
plt.ylabel("Journal")
plt.tight_layout()
plt.savefig("top_journals.png")
plt.close()

# Word cloud of paper titles
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(all_titles)
plt.figure(figsize=(10,6))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.title("Word Cloud of Paper Titles")
plt.tight_layout()
plt.savefig("title_wordcloud.png")
plt.close()

# Paper counts by source
plt.figure(figsize=(10,6))
sns.barplot(y=source_counts.index, x=source_counts.values, color="lightgreen")
plt.title("Distribution of Papers by Source")
plt.xlabel("Number of Papers")
plt.ylabel("Source")
plt.tight_layout()
plt.savefig("papers_by_source.png")
plt.close()

print("Analysis complete. Charts saved as:")
print("- publications_by_year.png")
print("- top_journals.png")
print("- title_wordcloud.png")
print("- papers_by_source.png")
print("\nMost common words in titles:", common_words)
