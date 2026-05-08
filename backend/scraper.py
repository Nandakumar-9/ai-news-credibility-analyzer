from newspaper import Article
from urllib.parse import urlparse


def extract_article_from_url(url):
    try:
        article = Article(url)
        article.download()
        article.parse()

        domain = urlparse(url).netloc

        return {
            "title": article.title,
            "text": article.text,
            "authors": article.authors,
            "publish_date": str(article.publish_date),
            "source": domain
        }

    except Exception as e:
        return {
            "error": str(e)
        }