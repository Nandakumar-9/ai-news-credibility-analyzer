# AI News Credibility Analyzer

An AI-powered Final Year AIML Project that analyzes news articles for credibility, bias, clickbait patterns, source trustworthiness, and explainable reasoning using Machine Learning and Natural Language Processing.

This system helps users determine whether a news article is reliable or suspicious by combining multiple AI modules instead of relying on a single prediction.

---

# Project Overview

Fake news spreads quickly across digital platforms and often misleads readers before proper fact-checking happens.

This project solves that problem by building an intelligent news verification system that evaluates:

* Fake news probability
* Clickbait detection
* Bias detection
* Source credibility
* Explainable AI reasoning
* Final verdict generation

The goal is to create a practical AI decision engine instead of simply displaying prediction scores.

---

# Main Features

## 1. Fake News Detection

Uses a custom-trained DistilBERT model trained on fake news datasets to classify articles as:

* Likely Reliable
* Suspicious

This replaces basic sentiment models and makes the system much stronger.

---

## 2. Clickbait Detection

Detects exaggerated, sensational, and manipulative headlines such as:

* BREAKING!!!
* Secret exposed
* Shocking truth
* You won’t believe this

This helps identify misleading presentation styles.

---

## 3. Bias Detection

Analyzes article language for strong political, emotional, or opinion-heavy bias.

This helps detect emotionally manipulative content.

---

## 4. Source Credibility Score

Evaluates how trustworthy the source domain is.

Examples:

* BBC → High Trust
* Reuters → High Trust
* Unknown blogs → Lower Trust

This improves practical reliability.

---

## 5. LIME Explainable AI

Shows why an article was flagged by highlighting important words influencing the prediction.

Example:

* conspiracy (+0.34)
* secret (+0.29)
* hidden (+0.18)

This makes the model transparent and viva-friendly.

---

## 6. Final Verdict Engine

Combines all AI modules and produces a business-style decision such as:

* Reliable
* Suspicious
* Highly Suspicious
* Biased but Trusted
* Low Source Credibility Warning
* Clickbait-heavy but Reliable

This is one of the strongest features of the project.

---

## 7. URL + Manual Text Analysis

Users can either:

* Paste a news article URL

OR

* Paste article text manually

This makes the system flexible and practical.

---

## 8. Professional Frontend Dashboard

Includes:

* Final Verdict Card
* Score Cards
* Radar Chart
* Score Breakdown Chart
* Explainability Section
* Article Preview

This creates strong demo and viva impact.

---

# Tech Stack

## Backend

* Python
* Flask
* Flask-CORS
* Transformers
* Hugging Face
* DistilBERT
* LIME
* Newspaper3k
* NLTK
* Scikit-learn
* Pandas

---

## Frontend

* React
* Axios
* Recharts
* Lucide React
* Sonner
* CSS

---

# Project Structure

```text
AI-News-Credibility-Analyzer/
│
├── backend/
│   ├── app.py
│   ├── model_loader.py
│   ├── fake_news.py
│   ├── clickbait.py
│   ├── bias_detection.py
│   ├── explainability.py
│   ├── source_score.py
│   ├── final_verdict.py
│   ├── scraper.py
│   ├── utils.py
│   ├── prepare_dataset.py
│   ├── train_fake_news.py
│   ├── requirements.txt
│   └── fake_news_model/
│
├── frontend/
│   ├── src/
│   │   ├── App.js
│   │   ├── App.css
│   │   └── index.js
│   │
│   └── package.json
│
├── final_dataset.csv
├── README.md
└── .gitignore
```

---

# How It Works

## Step 1

User provides:

* URL

or

* Article text

---

## Step 2

Article content is extracted and preprocessed.

---

## Step 3

The system runs:

* Fake News Detection
* Clickbait Detection
* Bias Detection
* Source Credibility Check

---

## Step 4

LIME Explainable AI identifies important words.

---

## Step 5

Final Verdict Engine combines everything and produces the final decision.

---

## Step 6

Frontend displays results using charts and visual reports.

---

# Running Backend Locally

## Step 1

Move to backend folder

```bash
cd backend
```

---

## Step 2

Activate virtual environment

```bash
venv\Scripts\activate
```

---

## Step 3

Run backend server

```bash
python app.py
```

Backend runs on:

```text
http://127.0.0.1:5000
```

---

# Running Frontend Locally

## Step 1

Move to frontend folder

```bash
cd frontend
```

---

## Step 2

Install packages

```bash
npm install
```

---

## Step 3

Run frontend

```bash
npm start
```

Frontend runs on:

```text
http://localhost:3000
```

---

# Model Training

Custom fake news model is trained using:

* FakeNewsNet-style dataset
* DistilBERT fine-tuning

Training files:

```text
prepare_dataset.py
train_fake_news.py
```

Generated model:

```text
fake_news_model/
```

This makes the project significantly stronger than using basic pretrained sentiment models.

---

# Deployment

## Backend Deployment

Platform:

* Hugging Face Spaces (Docker)

---

## Frontend Deployment

Platform:

* Vercel

---

# Final Project Value

This project is strong for:

* Final Year Submission
* Project Viva
* Placement Interviews
* Resume Projects
* LinkedIn Portfolio
* AIML Demonstration Projects

It shows:

* NLP
* Transformers
* Explainable AI
* Full Stack Integration
* Real-world AI Product Thinking

which makes it much stronger than basic college projects.

---

# Future Improvements

Possible future upgrades:

* Larger dataset training
* RoBERTa / DeBERTa model upgrade
* Real-time news verification
* Live fact-checking APIs
* Multilingual support
* User history dashboard
* Admin monitoring panel

---

# Author

## Nanda Kumar Yejarla

BTech AIML Final Year Project

AI News Credibility Analyzer

---

# Final Note

AI analysis should support human judgment, not replace it.

Always verify critical information using trusted primary sources.
