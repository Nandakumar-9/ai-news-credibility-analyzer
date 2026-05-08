from transformers import pipeline

print("Loading trained Fake News model...")

# -----------------------------------
# Custom Trained Fake News Model
# -----------------------------------

fake_news_classifier = pipeline(
    "text-classification",
    model="./fake_news_model",
    tokenizer="./fake_news_model"
)

print("Custom Fake News model loaded successfully.")

# -----------------------------------
# Clickbait Detection Model
# -----------------------------------

clickbait_classifier = pipeline(
    "text-classification",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

print("Clickbait model loaded successfully.")

# -----------------------------------
# Bias Detection Model
# -----------------------------------

bias_classifier = pipeline(
    "text-classification",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

print("Bias Detection model loaded successfully.")

print("All AI models loaded successfully.")