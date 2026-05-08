from lime.lime_text import LimeTextExplainer
from model_loader import fake_news_classifier
import numpy as np


def explain_prediction(text):
    try:
        explainer = LimeTextExplainer(
            class_names=["Reliable", "Suspicious"]
        )

        # -----------------------------------
        # LIME Predictor Function
        # Must return NumPy 2D array
        # -----------------------------------

        def predictor(texts):
            probabilities = []

            for item in texts:
                result = fake_news_classifier(item[:512])[0]

                label = result["label"]
                score = result["score"]

                # LABEL_1 = Fake (Suspicious)
                # LABEL_0 = Real (Reliable)

                if label == "LABEL_1":
                    probs = [1 - score, score]
                else:
                    probs = [score, 1 - score]

                probabilities.append(probs)

            return np.array(probabilities)

        # -----------------------------------
        # Generate Explanation
        # -----------------------------------

        explanation = explainer.explain_instance(
            text[:1000],
            predictor,
            num_features=5
        )

        important_words = []

        for word, weight in explanation.as_list():
            important_words.append(
                f"{word} ({round(weight, 2)})"
            )

        return important_words

    except Exception as e:
        print("LIME Error:", str(e))
        return ["Explanation unavailable"]