from model_loader import clickbait_classifier


def detect_clickbait(title):
    try:
        title = title[:512]

        result = clickbait_classifier(title)[0]

        label = result["label"]
        score = round(result["score"] * 100, 2)

        if label == "NEGATIVE":
            clickbait_score = score
        else:
            clickbait_score = 100 - score

        return clickbait_score

    except Exception as e:
        print("Clickbait Error:", str(e))
        return 50