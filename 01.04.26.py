import re
import math

def preprocess(text):

    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    tokens = text.split()
    stop_words = {'the', 'is', 'here', 'do', 'not', 'or', 'a', 'an', 'and'}
    tokens = [t for t in tokens if t not in stop_words]
    return tokens   ##  The news is fake. → ['news','fake']


sents = [
    "The news mentioned here is fake.",
    "Audience do not encourage fake news.",
    "Fake news is false or misleading"
]

clean_sents = []
for s in sents:
    clean = preprocess(s)
    clean_sents.append(clean)

print("Очищенные предложения:")
for i, cs in enumerate(clean_sents, 1):
    print(f"{i}. {cs}")


vocab = sorted(list({word for sent in clean_sents for word in sent}))
print("\nУникальные слова (словарь):", vocab)


freq = {}
for sent in clean_sents:
    for w in sent:
        freq[w] = freq.get(w, 0) + 1  ###   为了统计词汇出现的次数

freq_sorted = dict(sorted(freq.items(), key=lambda x: -x[1]))
print("\nЧастотный словарь:")
for w, c in freq_sorted.items():
    print(f"{w}: {c}")


def binary_bow(sent, vocab):
    return [1 if w in sent else 0 for w in vocab]

binary_vectors = [binary_bow(s, vocab) for s in clean_sents]
print("\nBinary BoW векторы:")
for v in binary_vectors:
    print(v)


def count_bow(sent, vocab):
    return [sent.count(w) for w in vocab]

count_vectors = [count_bow(s, vocab) for s in clean_sents]
print("\nCount BoW векторы:")
for v in count_vectors:
    print(v)


def tf_idf_all(docs, vocab):   ###   TF-IDF = TF × IDF
    N = len(docs)
    # IDF
    idf = {}
    for w in vocab:
        df = sum(1 for doc in docs if w in doc)
        idf[w] = math.log(N / (df + 1e-6))
    # TF-IDF
    tfidf_docs = []
    for doc in docs:
        tfidf = {}
        for w in doc:
            tf = doc.count(w) / len(doc)
            tfidf[w] = tf * idf[w]
        vec = [tfidf.get(w, 0) for w in vocab]
        tfidf_docs.append(vec)
    return tfidf_docs

tfidf_vecs = tf_idf_all(clean_sents, vocab)
print("\nTF-IDF векторы:")
for v in tfidf_vecs:
    print([round(x, 2) for x in v])