import pandas as pd
from sklearn.model_selection import train_test_split
from datasets import Dataset
from transformers import (
    DistilBertTokenizer,
    DistilBertForSequenceClassification,
    TrainingArguments,
    Trainer
)
import numpy as np
from sklearn.metrics import accuracy_score, precision_recall_fscore_support

# -----------------------------------
# Load Dataset
# -----------------------------------

print("Loading final_dataset.csv...")

df = pd.read_csv("final_dataset.csv")

print("Dataset Loaded Successfully")
print(df.head())

# Keep required columns only
df = df[["text", "label"]]

# Remove null rows
df = df.dropna()

# Remove extremely short articles
df = df[df["text"].str.len() > 200]

print(f"Total training records: {len(df)}")

# -----------------------------------
# Train-Test Split
# -----------------------------------

train_texts, test_texts, train_labels, test_labels = train_test_split(
    df["text"].tolist(),
    df["label"].tolist(),
    test_size=0.2,
    random_state=42,
    stratify=df["label"]
)

train_dataset = Dataset.from_dict({
    "text": train_texts,
    "label": train_labels
})

test_dataset = Dataset.from_dict({
    "text": test_texts,
    "label": test_labels
})

# -----------------------------------
# Tokenizer
# -----------------------------------

print("Loading tokenizer...")

tokenizer = DistilBertTokenizer.from_pretrained(
    "distilbert-base-uncased"
)


def tokenize_function(example):
    return tokenizer(
        example["text"],
        padding="max_length",
        truncation=True,
        max_length=512
    )


print("Tokenizing training dataset...")
train_dataset = train_dataset.map(tokenize_function, batched=True)

print("Tokenizing testing dataset...")
test_dataset = test_dataset.map(tokenize_function, batched=True)

# -----------------------------------
# Model
# -----------------------------------

print("Loading DistilBERT model...")

model = DistilBertForSequenceClassification.from_pretrained(
    "distilbert-base-uncased",
    num_labels=2
)

# -----------------------------------
# Metrics
# -----------------------------------

def compute_metrics(pred):
    labels = pred.label_ids
    preds = np.argmax(pred.predictions, axis=1)

    precision, recall, f1, _ = precision_recall_fscore_support(
        labels,
        preds,
        average="binary"
    )

    acc = accuracy_score(labels, preds)

    return {
        "accuracy": acc,
        "f1": f1,
        "precision": precision,
        "recall": recall
    }

# -----------------------------------
# Training Arguments
# -----------------------------------

training_args = TrainingArguments(
    output_dir="./results",
    eval_strategy="epoch",
    save_strategy="epoch",
    learning_rate=2e-5,
    per_device_train_batch_size=8,
    per_device_eval_batch_size=8,
    num_train_epochs=3,
    weight_decay=0.01,
    logging_dir="./logs",
    logging_steps=100,
    save_total_limit=2,
    load_best_model_at_end=True,
    metric_for_best_model="f1",
    greater_is_better=True,
    report_to="none"
)

# -----------------------------------
# Trainer
# -----------------------------------

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_dataset,
    eval_dataset=test_dataset,
    compute_metrics=compute_metrics
)

# -----------------------------------
# Start Training
# -----------------------------------

print("Training Started... Please wait.")

trainer.train()

print("Training Completed Successfully.")

# -----------------------------------
# Final Evaluation
# -----------------------------------

print("Evaluating Final Model...")

results = trainer.evaluate()

print("Final Evaluation Results:")
print(results)

# -----------------------------------
# Save Final Model
# -----------------------------------

print("Saving trained model...")

model.save_pretrained("./fake_news_model")
tokenizer.save_pretrained("./fake_news_model")

print("Model saved successfully in fake_news_model/")