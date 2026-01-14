from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

def match_jobs(resume_text, job_texts):
    resume_vec = model.encode([resume_text])
    job_vecs = model.encode(job_texts)

    index = faiss.IndexFlatL2(job_vecs.shape[1])
    index.add(job_vecs)

    distances, indices = index.search(resume_vec, k=5)
    return indices[0], distances[0]
