from model_loader import fake_news_classifier


def predict_fake_news(text):
    try:
        text = text[:512]

        result = fake_news_classifier(text)[0]

        label = result["label"]
        score = round(result["score"] * 100, 2)

        # LABEL_1 = Fake
        # LABEL_0 = Real
        if label == "LABEL_1":
            prediction = "Suspicious"
        else:
            prediction = "Likely Reliable"

        return prediction, score

    except Exception as e:
        print("Fake News Error:", str(e))
        return "Analysis Failed", 50