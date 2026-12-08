from hybridsearch import hybrid_retrieve
from bm25keywordsearch import bm25_retriever
from CreateVectorStore import vector_store
from dotenv import load_dotenv
from openai import OpenAI

def build_context(relevant_chunks):
    context = " "
    for doc,score in relevant_chunks:
        relevancy_score = score
        content         = doc.page_content
        metadata        = doc.metadata
        chunk_context = f"""
        Relevancy_score: {relevancy_score}
        Metadata: {metadata}
        Content: {content}        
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

if __name__=='__main__':
    load_dotenv()
    client = OpenAI()

    # question = 'Which companies Sayantan worked at?' # Sayantan worked at NextEra Energy, Humana, Unity Software, and Take-Two Interactive.
    # question = 'When was Sayantan working at HCA healthcare and at which location? What was his role at this company?' # I don't know.
    question = 'List the absolutely critical points from the terms and conditions document and simplify them for me.' # Sayantan was working at Take-Two Interactive from April 2021 to February 2023, and the location was New York, NY. His role at this company was Senior Data Scientist.
    relevant_chunks = hybrid_retrieve(question, vector_store, bm25_retriever, top_k=10)
    context = build_context(relevant_chunks)
    answer  = generate_answer(question, context, client)
    print(answer)

