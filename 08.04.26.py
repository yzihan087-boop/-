import re
import pandas as pd
from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
import pymorphy3
import nltk
from nltk.corpus import stopwords
import matplotlib.pyplot as plt
from sklearn.decomposition import LatentDirichletAllocation
import numpy as np

nltk.download('stopwords', quiet=True)

morph = pymorphy3.MorphAnalyzer()
stop_words = set(stopwords.words('russian'))

with open(r"C:\Users\Huawei\Desktop\_chat.txt", "r", encoding="utf-8") as f:
    chat_text = f.read()

print("Файл прочитан успешно!")

pattern = r"\[(.*?)\] (.*?): (.*?)(?=\n\[|$)"
messages = re.findall(pattern, chat_text, re.DOTALL)

data = []
for time, user, text in messages:
    if "本科女生" in user:
        user = "Гульназ"

    text = re.sub(r"<.*?>", "", text)
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"[\u4e00-\u9fff]", "", text)
    text = re.sub(r"\.(docx|pdf|pptx|jpg|png)", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\d", "", text)
    text = re.sub(r"_+", "", text)

    if len(text.strip()) > 0:
        data.append([user, text.strip()])

df = pd.DataFrame(data, columns=["Пользователь", "Текст"])

print("\n=== Все сообщения (нижний регистр) ===")
for index, row in df.iterrows():
    user = row["Пользователь"].lower()
    text = row["Текст"].lower()
    text = re.sub(r"[^\w\s]", "", text)
    if text.strip():
        print(f"{user}: {text.strip()}")

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    words = text.split()
    result = []
    for word in words:
        if len(word) > 2 and word not in stop_words:
            result.append(morph.parse(word)[0].normal_form)
    return " ".join(result)

df["Обработанный"] = df["Текст"].apply(clean_text)

all_words = []
for processed_text in df["Обработанный"]:
    all_words.extend(processed_text.split())

top_words = Counter(all_words).most_common(10)

print("\n=== Самые частые слова (ключевые) ===")
for word, count in top_words:
    print(f"{word}: {count}")

words = [w[0] for w in top_words]
counts = [w[1] for w in top_words]

plt.rcParams['font.sans-serif'] = ['DejaVu Sans']
plt.figure(figsize=(10, 5))
plt.bar(words, counts, color='#4CAF50')
plt.title("Самые частые слова в чате", fontsize=14)
plt.xlabel("Слова")
plt.ylabel("Количество повторений")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

vec_lda = TfidfVectorizer()
lda_matrix = vec_lda.fit_transform(df["Обработанный"])
lda = LatentDirichletAllocation(n_components=2, random_state=42)
lda.fit(lda_matrix)
feature_names = vec_lda.get_feature_names_out()

print("\n=== Тематическое моделирование LDA ===")
for idx, topic in enumerate(lda.components_):
    top_words_topic = [feature_names[i] for i in topic.argsort()[-7:]]
    print(f"Тема {idx+1}: {', '.join(top_words_topic)}")

grouped = df.groupby("Пользователь")["Обработанный"].apply(" ".join)
vec = TfidfVectorizer()
matrix = vec.fit_transform(grouped)

np.random.seed(42)
kmeans = KMeans(n_clusters=2, n_init=10, random_state=42)
clusters = kmeans.fit_predict(matrix)

print("\n=== Результат кластеризации ===")
users = grouped.index.tolist()
for i in range(len(users)):
    print(f"{users[i]} -> Кластер {clusters[i]}")