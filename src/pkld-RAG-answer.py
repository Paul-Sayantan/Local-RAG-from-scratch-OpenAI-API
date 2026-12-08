import pickle
from sklearn.metrics.pairwise import cosine_similarity
from dotenv import load_dotenv
from openai import OpenAI
import os
from sentence_transformers import SentenceTransformer
import numpy as np
from query_aware import is_comprehensive_query

load_dotenv()
client = OpenAI()

model = SentenceTransformer('all-MiniLM-L6-v2')

with open('listofchunkdicts.pkl','rb') as file:
    listofchunkdicts = pickle.load(file)

def retrieve_chunks(question, chunks, model, top_k=3):
    #generate question embedding
    question_embedding = model.encode(question)
    # calculate similarity against all chunks
    embeddings = [chunk['embedding'] for chunk in chunks]
    embedding_nparray = np.array(embeddings)
    similarity_scores = cosine_similarity(
        question_embedding.reshape(1,-1),
        embedding_nparray
    )
    similarity_scores = similarity_scores.flatten()
    for i,chunk in enumerate(chunks):
        chunk['similarity'] = similarity_scores[i]
    #descending order of chunk indices as per score
    sorted_indices = np.argsort(similarity_scores)[::-1]
    
    relevant_chunks = []
    #if question is comprehensive
    is_query_comprehensive = is_comprehensive_query(question)
    if is_query_comprehensive:
        top_k = len(chunks)
    top_chunks = sorted_indices[:top_k]
    relevant_chunks = [chunks[i] for i in top_chunks]
    print("Chunks Retrieved:",len(relevant_chunks))
    return relevant_chunks

def build_context(relevant_chunks):
    context = " "
    for chunk in relevant_chunks:
        Source = chunk['source']
        Page   = chunk['page']
        Content= chunk['text']
        chunk_context = f"""
        Source: {Source}
        Page: {Page}
        Content: {Content}        
        """
        context += chunk_context + '\n\n'
    return context

def generate_answer(question, context, client):
    prompt = f"""
    Answer only using the context below.

    Context:
    {context}
    Question:
    {question}
    """
    response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages = [
        {"role": "system", 
         "content": "Answer only using the provided context. "
         "If information is missing, say you don't know."},
        {
            "role": "user",
            "content": prompt,
        }
    ],
    )

    return response.choices[0].message.content

###
# Run the complete RAG pipeline
###
question = "The names of all companies that Sayantan worked at?"
relevant_chunks = retrieve_chunks(question, listofchunkdicts, model, top_k=3)
context = build_context(relevant_chunks)
answer  = generate_answer(question, context, client)
print(answer)

# (.venv) PS C:\Users\Sayantan Paul\all_my_folders\rag-learning> & "c:/Users/Sayantan Paul/all_my_folders/rag-learning/.venv/Scripts/python.exe" "c:/Users/Sayantan Paul/all_my_folders/rag-learning/src/pkld-RAG-answer.py"
# Loading weights: 100%|█████████████████████████████████████████████████████████████████████████████████████████████████| 103/103 [00:00<00:00, 2328.18it/s]
# Chunks Retrieved: 21
# 1. NextEra Energy
# 2. Humana
# 3. Take-Two Interactive
# 4. Deere & Company
# 5. HCA Healthcare
# 6. Unity Software
# 7. Anonyous Software

