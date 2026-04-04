import nltk
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import pandas as pd
import re
import numpy as np
import pymorphy3

rus_stopwords = list(stopwords.words('russian'))
morph = pymorphy3.MorphAnalyzer()

i = 1
def clean_text(text):
    text = re.sub(r"[^а-яА-ЯеЁa-zA-Z\s]", ' ', text)
    text = re.sub(r"\s+", ' ', text)
    text = text.lower().strip()
    lemmas = []
    for token in text:
        if token not in rus_stopwords:
            # lemma = morph.parse(token)[0].normal_form
            lemmas.append(token)
    global i
    print("текст обработан ", i)
    i += 1
    return text

news_corp = pd.read_csv("base_news_text.csv")
news_corp["clean"] = (
    news_corp["news_title"] + news_corp["summary_text"]
)
news_corp["clean"] = news_corp["clean"].map(clean_text)

comp_corp = pd.read_csv("base_competency_text_full.csv")
comp_corp["clean"] = (
    comp_corp["competency_name"] + " " +
    comp_corp["category"] + " " +
    comp_corp["description_text"] + " " +
    comp_corp["task_text"] + " " +
    comp_corp["criteria_text"]
)

# comp_corp["clean"] = comp_corp["clean"].map(clean_text)

vectorizer = TfidfVectorizer(
    stop_words=rus_stopwords,
    min_df=3,
    max_df=0.8,
    ngram_range=(1, 2),
    max_features=8000,
    sublinear_tf=True
)

X = vectorizer.fit_transform(news_corp["clean"])

scores = []
for k in range(3, 10):
    model = KMeans(
        n_clusters=6,
        n_init=20,
        random_state=42
    )
    labels = model.fit_predict(X)
    score = silhouette_score(X, labels)
    scores.append((k, score))

print(scores)
    
news_corp["cluster"] = labels
print(news_corp) 
print(news_corp['cluster'].value_counts())
terms = vectorizer.get_feature_names_out()

for cluster_id in range(model.n_clusters):
    center = model.cluster_centers_[cluster_id]
    top_idx = np.argsort(center)[::-1][:10]
    top_words = [terms[i] for i in top_idx]

    print("Кластер ", cluster_id)
    print(" ".join(top_words))
    print()
 
print(news_corp['clean'][news_corp["cluster"] == 3])