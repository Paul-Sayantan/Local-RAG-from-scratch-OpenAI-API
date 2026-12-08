from langchain.tools import tool
from rrf_rag_answer import build_context
from hybridsearch import hybrid_retrieve
from bm25keywordsearch import bm25_retriever
from CreateVectorStore import vector_store


@tool
def terms_doc_rag(question):
    """Search the Terms and Conditions document and answer questions about billing traps,
    IP ownership, data privacy, arbitration clauses, termination rules, and liability using retrieved document content."""
    relevant_chunks = hybrid_retrieve(
        question,
        vector_store,
        bm25_retriever,
        top_k=30
    )
    context = build_context(relevant_chunks)
    return context


if __name__=='__main__':
    
    res = terms_doc_rag.invoke({
        'question': 'which companies did Krishna work at?' # Krishna worked at Amazon and General Motors.
    })
    print(res)



# from dotenv import load_dotenv
# from openai import OpenAI

# load_dotenv()
# client = OpenAI()
# @tool
# def resume_rag(question):
#     """Search the user's resume and answer questions about work experience,
#     companies, education, skills, and projects using retrieved resume content."""
#     relevant_chunks = hybrid_retrieve(
#         question,
#         vector_store,
#         bm25_retriever,
#         top_k=3
#     )
#     context = build_context(relevant_chunks)
#     answer = generate_answer(question, context, client)

#     return answer
