import pandas as pd

print("Loading dataset files...")

# -----------------------------------
# Load Fake News
# -----------------------------------

fake1 = pd.read_csv("dataset/fakenewsnet/BuzzFeed_fake_news_content.csv")
fake2 = pd.read_csv("dataset/fakenewsnet/PolitiFact_fake_news_content.csv")

# -----------------------------------
# Load Real News
# -----------------------------------

real1 = pd.read_csv("dataset/fakenewsnet/BuzzFeed_real_news_content.csv")
real2 = pd.read_csv("dataset/fakenewsnet/PolitiFact_real_news_content.csv")

# -----------------------------------
# Add Labels
# -----------------------------------

fake1["label"] = 1
fake2["label"] = 1

real1["label"] = 0
real2["label"] = 0

# -----------------------------------
# Combine All
# -----------------------------------

df = pd.concat(
    [fake1, fake2, real1, real2],
    ignore_index=True
)

print(f"Total raw records: {len(df)}")

# -----------------------------------
# Find Best Text Column
# -----------------------------------

possible_text_columns = ["text", "content", "title"]

selected_column = None

for col in possible_text_columns:
    if col in df.columns:
        selected_column = col
        break

if not selected_column:
    print("No valid text column found.")
    print("Available columns:", df.columns)
    exit()

df = df[[selected_column, "label"]]
df.columns = ["text", "label"]

# -----------------------------------
# Clean Data
# -----------------------------------

df = df.dropna()
df = df[df["text"].str.len() > 100]

print(f"Final cleaned records: {len(df)}")

# -----------------------------------
# Save Final CSV
# -----------------------------------

df.to_csv(
    "final_dataset.csv",
    index=False,
    encoding="utf-8"
)

print("final_dataset.csv created successfully.")