def generate_final_verdict(
    prediction,
    credibility_score,
    source_score,
    clickbait_score,
    bias_score
):
    """
    Smart Final Verdict Engine
    Combines all module outputs into one final decision
    """

    # -----------------------------------
    # Highly Suspicious
    # -----------------------------------
    if (
        prediction == "Suspicious"
        and source_score < 50
        and clickbait_score > 70
    ):
        return "Highly Suspicious"

    # -----------------------------------
    # Suspicious
    # -----------------------------------
    if (
        prediction == "Suspicious"
        and credibility_score < 70
    ):
        return "Suspicious"

    # -----------------------------------
    # Biased but Trusted
    # -----------------------------------
    if (
        source_score >= 75
        and bias_score > 65
    ):
        return "Biased but Trusted"

    # -----------------------------------
    # Clickbait-heavy but Reliable
    # -----------------------------------
    if (
        source_score >= 70
        and clickbait_score > 70
    ):
        return "Clickbait-heavy but Reliable"

    # -----------------------------------
    # Low Source Credibility Warning
    # -----------------------------------
    if (
        source_score < 50
        and prediction == "Likely Reliable"
    ):
        return "Low Source Credibility Warning"

    # -----------------------------------
    # Reliable
    # -----------------------------------
    return "Reliable"