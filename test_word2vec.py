from gensim.models import Word2Vec

# 1. Namma training data (List of words)
# Real-time la idhu periya text file-a tokenise panni varum.
sentences = [
    ["python", "is", "great", "for", "artificial", "intelligence", "and", "data", "science"],
    ["fastapi", "is", "a", "fast", "backend", "framework", "in", "python"],
    ["react", "is", "used", "for", "building", "interactive", "frontend", "dashboards"],
    ["mongodb", "is", "a", "nosql", "database", "often", "used", "with", "fastapi", "and", "react"],
    ["machine", "learning", "models", "are", "built", "using", "python"],
    ["natural", "language", "processing", "is", "a", "core", "part", "of", "artificial", "intelligence"]
]

print("Model train aaguthu... Wait pannunga...\n")

# 2. Word2Vec Model Training
# vector_size: Oru word-a evalo numbers-a represent panna porom (dimensions)
# window: Context-kku munnadiyum pinnadiyum evlo words paakanum
# min_count: Minimum 1 time aachum intha word dataset-la irukkanum
model = Word2Vec(sentences, vector_size=10, window=3, min_count=1, workers=1)

print("--- Training Success! ---\n")

# 3. Model Output Test Panrom

# Question 1: 'python' ngra word-kku meaning/context wise similar aana words enna?
print("Words similar to 'python':")
similar_to_python = model.wv.most_similar('python', topn=3)
for word, score in similar_to_python:
    print(f" -> {word} (Score: {score:.4f})")

print("\n-------------------------------------------------\n")

# Question 2: 'fastapi' ngra word-oda mathematical vector (array of numbers) epdi irukku?
print("Mathematical vector representation of 'fastapi':")
fastapi_vector = model.wv['fastapi']
print(fastapi_vector)