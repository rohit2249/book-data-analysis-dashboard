import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------------
# PAGE CONFIG
# -----------------------------------

st.set_page_config(
    page_title="Book Analysis Dashboard",
    layout="wide"
)

# -----------------------------------
# LOAD DATA
# -----------------------------------

df = pd.read_csv("books.csv")

# Clean price column
df["Price"] = df["Price"].str.replace("£", "", regex=False)
df["Price"] = df["Price"].astype(float)

# -----------------------------------
# TITLE
# -----------------------------------

st.title("📚 Book Data Analysis Dashboard")

st.markdown("Analyze book prices, ratings, and trends using scraped data.")

# -----------------------------------
# SIDEBAR FILTER
# -----------------------------------

st.sidebar.header("Filter Books")

selected_rating = st.sidebar.selectbox(
    "Select Rating",
    ["All"] + sorted(df["Rating"].unique())
)

if selected_rating != "All":
    filtered_df = df[df["Rating"] == selected_rating]
else:
    filtered_df = df

# -----------------------------------
# METRICS
# -----------------------------------

st.subheader("📌 Key Insights")

col1, col2, col3 = st.columns(3)

col1.metric("Total Books", len(filtered_df))

col2.metric(
    "Average Price",
    f"£{filtered_df['Price'].mean():.2f}"
)

col3.metric(
    "Highest Price",
    f"£{filtered_df['Price'].max():.2f}"
)

# -----------------------------------
# DATASET TABLE
# -----------------------------------

st.subheader("📖 Book Dataset")

st.dataframe(filtered_df)

# -----------------------------------
# CHART 1 - RATINGS DISTRIBUTION
# -----------------------------------

st.subheader("⭐ Ratings Distribution")

rating_order = ["One", "Two", "Three", "Four", "Five"]

rating_counts = (
    filtered_df["Rating"]
    .value_counts()
    .reindex(rating_order, fill_value=0)
)

fig1, ax1 = plt.subplots(figsize=(7,4))

bars = ax1.bar(
    rating_counts.index,
    rating_counts.values
)

ax1.set_xlabel("Ratings")
ax1.set_ylabel("Number of Books")
ax1.set_title("Distribution of Book Ratings")

# Labels on bars
for bar in bars:
    yval = bar.get_height()

    ax1.text(
        bar.get_x() + bar.get_width()/2,
        yval + 1,
        int(yval),
        ha='center'
    )

st.pyplot(fig1)

# -----------------------------------
# CHART 2 - PRICE CATEGORY
# -----------------------------------

st.subheader("💰 Book Distribution by Price Category")

price_bins = [0, 20, 40, 60, 80]

price_labels = [
    "Budget (£0-20)",
    "Affordable (£20-40)",
    "Premium (£40-60)",
    "Luxury (£60-80)"
]

filtered_df["Price Category"] = pd.cut(
    filtered_df["Price"],
    bins=price_bins,
    labels=price_labels
)

price_category_counts = (
    filtered_df["Price Category"]
    .value_counts()
    .sort_index()
)

fig2, ax2 = plt.subplots(figsize=(8,5))

bars = ax2.bar(
    price_category_counts.index,
    price_category_counts.values
)

ax2.set_xlabel("Price Categories")
ax2.set_ylabel("Number of Books")
ax2.set_title("Book Price Categories")

# Add labels
for bar in bars:
    yval = bar.get_height()

    ax2.text(
        bar.get_x() + bar.get_width()/2,
        yval + 1,
        int(yval),
        ha='center'
    )

st.pyplot(fig2)

# -----------------------------------
# CHART 3 - TOP EXPENSIVE BOOKS
# -----------------------------------

st.subheader("🏆 Top 5 Most Expensive Books")

top_books = (
    filtered_df
    .sort_values(by="Price", ascending=False)
    .head(5)
)

fig3, ax3 = plt.subplots(figsize=(10,5))

bars = ax3.bar(
    top_books["Title"],
    top_books["Price"]
)

ax3.set_xlabel("Book Title")
ax3.set_ylabel("Price (£)")
ax3.set_title("Top 5 Most Expensive Books")

plt.xticks(rotation=15)

# Price labels
for bar in bars:
    yval = bar.get_height()

    ax3.text(
        bar.get_x() + bar.get_width()/2,
        yval + 0.5,
        f"£{yval:.2f}",
        ha='center'
    )

st.pyplot(fig3)

# -----------------------------------
# CHART 4 - AVERAGE PRICE BY RATING
# -----------------------------------

st.subheader("📊 Average Price by Rating")

avg_price_rating = (
    filtered_df
    .groupby("Rating")["Price"]
    .mean()
    .reindex(rating_order)
)

fig4, ax4 = plt.subplots(figsize=(7,4))

bars = ax4.bar(
    avg_price_rating.index,
    avg_price_rating.values
)

ax4.set_xlabel("Ratings")
ax4.set_ylabel("Average Price (£)")
ax4.set_title("Average Book Price by Rating")

# Labels
for bar in bars:
    yval = bar.get_height()

    ax4.text(
        bar.get_x() + bar.get_width()/2,
        yval + 0.3,
        f"£{yval:.2f}",
        ha='center'
    )

st.pyplot(fig4)

# -----------------------------------
# FINAL INSIGHTS
# -----------------------------------

st.subheader("📈 Final Insights")

st.write(
    """
    - Most books belong to the premium price category.
    - Higher-rated books generally have higher average prices.
    - The dashboard helps analyze pricing and rating trends effectively.
    """
)