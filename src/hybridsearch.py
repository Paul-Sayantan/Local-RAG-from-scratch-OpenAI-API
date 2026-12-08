from langchain_community.retrievers import BM25Retriever
from CreateVectorStore import langchain_document_list, langchain_chunker
from CreateVectorStore import vector_store

from pathlib import Path

def rrf(vector_search_res,keyword_search_res, k=60):
    scores={}
    #preserve the documents
    documents = {}
    for rank, (doc,score) in enumerate(vector_search_res,start=1):
        scores[doc.page_content] =  scores.get(doc.page_content,0) + 1 / (k+rank)
        documents[doc.page_content] = doc
    for rank, doc in enumerate(keyword_search_res,start=1):
        # scores.get(..., 0) retrieves the existing score or starts at zero.
        # adds the new RRF contribution to the existing score
        scores[doc.page_content] = scores.get(doc.page_content,0) + 1 / (k+rank)
        documents[doc.page_content] = doc
    sorted_scores=[]
    for k,v in scores.items():
        sorted_scores.append((v,k))
    sorted_scores = sorted(sorted_scores,reverse=True)
    final_sorted = []
    for scores,content in sorted_scores:
        doc_obj = documents[content]
        final_sorted.append((doc_obj, scores))
    return final_sorted

def hybrid_retrieve(question, vector_store, bm25_retriever, top_k=3):
    # 1. Vector search
    vector_search_res  = vector_store.similarity_search_with_score(question,k=2)
    # 2. Keyword search
    keyword_search_res = bm25_retriever.invoke(question)
    # 3. RRF fusion
    hybrid_res = rrf(vector_search_res,keyword_search_res)
    # 4. Return top_k documents
    return hybrid_res[:top_k]

if __name__ == '__main__':
    DOCUMENT_DIR  = Path('documents')
    doc_list = langchain_document_list(DOCUMENT_DIR)
    chunks = langchain_chunker(doc_list)

    #create the bm25 retriever
    bm25_retriever = BM25Retriever.from_documents(chunks)
    bm25_retriever.k = 3



    question = "When did Krishna work at Optum ?"
    # vector_search_res  = vector_store.similarity_search_with_score(question,k=3)
    vector_search_res  = vector_store.similarity_search_with_score(question,k=3) #,filter={"source": "Krishna_Desaboina.pdf"}

    keyword_search_res = bm25_retriever.invoke(question)

    # hybrid_res = rrf(vector_search_res,keyword_search_res)

    # for doc,score in hybrid_res:
    #     print("RRF score:", score)
    #     print("Content:", doc.page_content)
    #     print("Metadata:", doc.metadata)
    #     print("-" * 50)
# Q. Why documents[doc.page_content] = doc ?
# documents["Resume chunk A"] = doc_A  # Vector search
# documents["Resume chunk A"] = doc_A  # BM25 search
# The second assignment replaces the first value, but both refer to the same document content. Nothing important is lost.
# documents["Resume chunk A"] = doc_A
# documents["Resume chunk B"] = doc_B # Both entries remain because dictionary keys are different.
# We want the same chunk found by both retrieval methods to share one dictionary entry, allowing RRF to combine their scores.

##
# Inspect both retrievers independently
##
    print("\n--- VECTOR RESULTS ---")
    for doc, distance in vector_search_res:
        print("Source:", doc.metadata.get("source"))
        print("Page:", doc.metadata.get("page"))
        print("Distance:", distance)
        print("Content:", doc.page_content[:500])

    print("\n--- BM25 RESULTS ---")
    for doc in keyword_search_res:
        print("Source:", doc.metadata.get("source"))
        print("Page:", doc.metadata.get("page"))
        print("Content:", doc.page_content[:500])

## Input ##
# Question: Check whether BM25 has both resumes indexed
    # from collections import Counter

    # print("BM25 indexed documents:")
    # print(Counter(
    #     doc.metadata.get("source")
    #     for doc in bm25_retriever.docs
    # ))

    # print("\nChroma indexed documents:")
    # data = vector_store.get(include=["metadatas"])
    # print(Counter(
    #     metadata.get("source")
    #     for metadata in data["metadatas"]
    # ))
## Output ##
# BM25 indexed documents:
# Counter({'Krishna_Desaboina.pdf': 16, 'resumeinpdf.pdf': 5})

# Chroma indexed documents:
# Counter({'Krishna_Desaboina.pdf': 16, 'resumeinpdf.pdf': 5})