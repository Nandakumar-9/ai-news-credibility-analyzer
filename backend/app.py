from flask import Flask, request, jsonify
from flask_cors import CORS

from scraper import extract_article_from_url
from utils import preprocess_text
from fake_news import predict_fake_news
from clickbait import detect_clickbait
from bias_detection import detect_bias
from explainability import explain_prediction
from source_score import get_source_score
from final_verdict import generate_final_verdict

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return "Backend Working"


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()

    url = data.get("url", "").strip()
    text = data.get("text", "").strip()

    # -----------------------------------
    # STEP 1: Get Article Content
    # -----------------------------------
    if url:
        article_data = extract_article_from_url(url)

        if "error" in article_data:
            return jsonify({
                "error": article_data["error"]
            }), 400

        article_text = article_data.get("text", "")
        source_name = article_data.get("source", "Unknown Source")

        if not article_text:
            return jsonify({
                "error": "Could not extract article content from URL"
            }), 400

    else:
        article_text = text
        source_name = "Manual Input"

        # Manual input fallback
        article_data = {
            "title": article_text[:150],
            "authors": [],
            "publish_date": None,
            "text": article_text
        }

        if not article_text:
            return jsonify({
                "error": "Please provide either a URL or article text"
            }), 400

    # -----------------------------------
    # STEP 2: Preprocess Text
    # -----------------------------------
    cleaned_text = preprocess_text(article_text)

    # -----------------------------------
    # STEP 3: AI Analysis
    # -----------------------------------

    # 1. Fake News Detection
    prediction, credibility_score = predict_fake_news(cleaned_text)

    # 2. Clickbait Detection
    # Better: use title if available
    headline = article_data.get("title", article_text[:150])
    clickbait_score = detect_clickbait(headline)

    # 3. Bias Detection
    bias_score = detect_bias(cleaned_text)

    # 4. Dynamic Source Credibility Score
    if url:
        source_score = get_source_score(url, article_data)
    else:
        # Neutral score for manually pasted content
        source_score = 50

    # 5. Explainable AI (only for suspicious content)
    # Works for BOTH:
    # 1. URL extracted articles
    # 2. Manual pasted text
    if prediction == "Suspicious":
        explanation = explain_prediction(article_text)
    else:
        explanation = [
            "Article appears reliable",
            "No strong fake-news indicators detected"
        ]

    # 6. Final Verdict Engine
    final_verdict = generate_final_verdict(
        prediction,
        credibility_score,
        source_score,
        clickbait_score,
        bias_score
    )

    # -----------------------------------
    # STEP 4: Final JSON Response
    # -----------------------------------
    result = {
        "prediction": prediction,
        "final_verdict": final_verdict,
        "credibility_score": credibility_score,
        "bias_score": bias_score,
        "clickbait_score": clickbait_score,
        "source_score": source_score,
        "source_name": source_name,
        "article_preview": article_text[:500],
        "explanation": explanation
    }

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)