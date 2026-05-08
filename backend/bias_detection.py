from model_loader import bias_classifier


def detect_bias(text):
    try:
        text = text[:512]

        result = bias_classifier(text)[0]

        label = result["label"]
        score = round(result["score"] * 100, 2)

        if label == "NEGATIVE":
            bias_score = score
        else:
            bias_score = 100 - score

        return bias_score

    except Exception as e:
        print("Bias Detection Error:", str(e))
        return 50