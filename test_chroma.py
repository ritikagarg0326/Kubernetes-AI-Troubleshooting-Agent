import chromadb

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="kubernetes_troubleshooting"
)

collection.add(
    documents=[
        "CrashLoopBackOff means a container repeatedly starts and crashes.",
        "ImagePullBackOff occurs when Kubernetes cannot pull an image.",
        "Pending pods may be caused by insufficient CPU or memory."
    ],
    ids=["error1", "error2", "error3"],
    embeddings=[
        [1.0, 0.0, 0.0],
        [0.0, 1.0, 0.0],
        [0.0, 0.0, 1.0]
    ]
)

results = collection.query(
    query_embeddings=[[1.0, 0.0, 0.0]],
    n_results=2
)

print(results["documents"])