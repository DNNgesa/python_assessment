with open("News Article for Python Assessment.txt", "r", encoding="utf-8") as file:
    article_text = file.read()

print("Article loaded! Character count:", len(article_text))