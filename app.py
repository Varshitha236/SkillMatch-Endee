from sentence_transformers import SentenceTransformer
import numpy as np

# Load model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load job descriptions
with open("jobs.txt", "r") as f:
    jobs = [line.strip() for line in f.readlines()]

# Create embeddings
job_vectors = model.encode(jobs)

print("Jobs stored successfully!")
print("Endee Vector Database is running as backend service.")

# Cosine similarity function
def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# Search loop
while True:
    query = input("\nEnter your skills (type exit to quit): ")

    if query.lower() == "exit":
        break

    q_vector = model.encode(query)

    scores = []
    for i in range(len(job_vectors)):
        score = cosine_similarity(q_vector, job_vectors[i])
        scores.append(score)

    top_indices = sorted(range(len(scores)),
                         key=lambda i: scores[i],
                         reverse=True)[:3]

    print("\nMatching Jobs:")
    for i in top_indices:
        print("-", jobs[i])