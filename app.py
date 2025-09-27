# app.py - Part 4: Streamlit Application

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# --- Load Data ---
df = pd.read_csv("metadata_cleaned.csv")

# --- Streamlit Layout ---
st.title("CORD-19 Data Explorer")
st.write("Interactive exploration of COVID-19 research papers (sample dataset)")

# --- Interactive Widgets ---
# Year range filter
min_year, max_year = int(df["year"].min()), int(df["year"].max())
year_range = st.slider("Select Year Range", min_year, max_year, (2020, 2021))

# Journal filter
journals = ["All"] + list(df["journal"].unique())
selected_journal = st.selectbox("Select Journal", journals)

# Apply filters
filtered_df = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]
if selected_journal != "All":
    filtered_df = filtered_df[filtered_df["journal"] == selected_journal]

# --- Show Sample of Data ---
st.subheader("Sample of Filtered Data")
st.dataframe(filtered_df.head(20))

# --- Visualizations ---
# 1. Publications by year
st.subheader("Publications by Year")
year_counts = filtered_df["year"].value_counts().sort_index()
fig, ax = plt.subplots(figsize=(8, 4))
sns.barplot(x=year_counts.index, y=year_counts.values, color="skyblue", ax=ax)
ax.set_title("Publications by Year")
ax.set_xlabel("Year")
ax.set_ylabel("Number of Papers")
st.pyplot(fig)

# 2. Top journals
st.subheader("Top Journals (in selection)")
top_journals = filtered_df["journal"].value_counts().head(10)
fig, ax = plt.subplots(figsize=(8, 5))
sns.barplot(y=top_journals.index, x=top_journals.values, color="salmon", ax=ax)
ax.set_title("Top 10 Journals")
ax.set_xlabel("Number of Papers")
ax.set_ylabel("Journal")
st.pyplot(fig)

# 3. Word cloud of paper titles
st.subheader("Word Cloud of Paper Titles")
all_titles = " ".join(filtered_df["title"].dropna().astype(str)).lower()
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(all_titles)
fig, ax = plt.subplots(figsize=(10, 5))
ax.imshow(wordcloud, interpolation="bilinear")
ax.axis("off")
st.pyplot(fig)

# 4. Papers by source
st.subheader("Distribution of Papers by Source")
source_counts = filtered_df["source_x"].value_counts().head(10)
fig, ax = plt.subplots(figsize=(8, 5))
sns.barplot(y=source_counts.index, x=source_counts.values, color="lightgreen", ax=ax)
ax.set_title("Top Sources")
ax.set_xlabel("Number of Papers")
ax.set_ylabel("Source")
st.pyplot(fig)

st.success("Done! Use the filters above to explore the dataset.")
