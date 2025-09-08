from newspaper import Article

def extract_content(url):
    try:
        article = Article(url)
        article.download()
        article.parse()
        try:
            article.nlp()
            summary = article.summary
        except:
            summary = article.text[:500]  # fallback

        return {
            "title": article.title,
            "summary": summary,
            "publish_date": article.publish_date,
            "authors": article.authors,
            "url": url
        }
    except Exception:
        return None
