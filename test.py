from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

sentences = [
    "Pod is restarting repeatedly",
    "Container is experiencing CrashLoopBackOff"
]

embeddings = model.encode(sentences)

print(embeddings.shape)