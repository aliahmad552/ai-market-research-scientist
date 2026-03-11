from newspaper import Article
from logger import logger
from dotenv import load_dotenv

load_dotenv()

def reader_node(state):

    logger.info("Reader agent running")

    articles = []

    for url in state["urls"]:

        try:

            article = Article(url)
            article.download()
            article.parse()

            articles.append(article.text)

        except:
            continue

    return {"articles": articles}