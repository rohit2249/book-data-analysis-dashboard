import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("books.csv")

# Clean price column
df["Price"] = df["Price"].str.replace("£", "", regex=False)
df["Price"] = df["Price"].astype(float)

# -----------------------------------
# Basic Dataset Information
# -----------------------------------

print("\nTotal Books:", len(df))
print("\nAverage Book Price: £", round(df["Price"].mean(), 2))
print("\nMost Expensive Book:")
print(df.loc[df["Price"].idxmax()])

# -----------------------------------
# Chart 1: Ratings Distribution
# -----------------------------------

rating_order = ["One", "Two", "Three", "Four", "Five"]

rating_counts = df["Rating"].value_counts().reindex(rating_order)

plt.figure(figsize=(8,5))

bars = plt.bar(rating_counts.index, rating_counts.values)

plt.xlabel("Book Ratings")
plt.ylabel("Number of Books")
plt.title("Distribution of Book Ratings")

# Add values on top of bars
for bar in bars:
    yval = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        yval + 1,
        int(yval),
        ha='center'
    )

plt.show()

# -----------------------------------
# Chart 2: Book Price Distribution
# -----------------------------------

plt.figure(figsize=(8,5))

plt.hist(df["Price"], bins=8)

plt.xlabel("Book Price (£)")
plt.ylabel("Number of Books")
plt.title("Distribution of Book Prices")

plt.show()

# -----------------------------------
# Chart 3: Top 5 Most Expensive Books
# -----------------------------------

top_books = df.sort_values(by="Price", ascending=False).head(5)

plt.figure(figsize=(10,5))

bars = plt.bar(top_books["Title"], top_books["Price"])

plt.xticks(rotation=15)

plt.xlabel("Book Title")
plt.ylabel("Price (£)")
plt.title("Top 5 Most Expensive Books")

# Add price labels
for bar in bars:
    yval = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        yval + 0.5,
        f"£{yval:.2f}",
        ha='center'
    )

plt.show()

# -----------------------------------
# Chart 4: Average Price by Rating
# -----------------------------------

st.subheader("📊 Average Price by Rating")

rating_order = ["One", "Two", "Three", "Four", "Five"]

avg_price_rating = (
    filtered_df
    .groupby("Rating")["Price"]
    .mean()
    .reindex(rating_order, fill_value=0)
)

fig4, ax4 = plt.subplots(figsize=(7,4))

bars = ax4.bar(
    avg_price_rating.index,
    avg_price_rating.values
)

ax4.set_xlabel("Ratings")
ax4.set_ylabel("Average Price (£)")
ax4.set_title("Average Book Price by Rating")

# Add labels on bars
for bar in bars:

    yval = bar.get_height()

    ax4.text(
        bar.get_x() + bar.get_width()/2,
        yval + 0.3,
        f"£{yval:.2f}",
        ha='center'
    )

st.pyplot(fig4)