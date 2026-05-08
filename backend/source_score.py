from urllib.parse import urlparse


def get_source_score(url, article_data=None):
    """
    Dynamic Hybrid Source Credibility Score
    Better handling for trusted vs unknown domains
    """

    trusted_sources = {
        "bbc.com": 95,
        "reuters.com": 96,
        "thehindu.com": 90,
        "indianexpress.com": 88,
        "ndtv.com": 85,
        "timesofindia.indiatimes.com": 80,
        "cnn.com": 87,
        "nytimes.com": 93
    }

    medium_sources = {
        "medium.com": 65,
        "substack.com": 60,
        "wordpress.com": 55,
        "blogspot.com": 50
    }

    suspicious_keywords = [
        "shocking",
        "secret",
        "exposed",
        "conspiracy",
        "viral",
        "miracle",
        "unbelievable"
    ]

    try:
        parsed = urlparse(url)
        domain = parsed.netloc.lower().replace("www.", "")

        print("DOMAIN:", domain)

        # -----------------------------------
        # 1. Trusted sources
        # -----------------------------------
        for source in trusted_sources:
            if source in domain:
                print("FINAL SOURCE SCORE:", trusted_sources[source])
                return trusted_sources[source]

        # -----------------------------------
        # 2. Medium-known publishing platforms
        # -----------------------------------
        for source in medium_sources:
            if source in domain:
                print("FINAL SOURCE SCORE:", medium_sources[source])
                return medium_sources[source]

        # -----------------------------------
        # 3. Default low score for unknown sites
        # -----------------------------------
        score = 40

        # -----------------------------------
        # 4. Improve using article metadata
        # -----------------------------------
        if article_data:
            title = article_data.get("title", "").lower()
            authors = article_data.get("authors", [])
            publish_date = article_data.get("publish_date")

            # suspicious title penalty
            for word in suspicious_keywords:
                if word in title:
                    score -= 10
                    break

            # author exists = slightly better
            if authors:
                score += 5

            # publish date exists = slightly better
            if publish_date:
                score += 5

        # safety clamp
        score = max(20, min(score, 70))

        print("FINAL SOURCE SCORE:", score)
        return score

    except Exception as e:
        print("Source Score Error:", str(e))
        return 35