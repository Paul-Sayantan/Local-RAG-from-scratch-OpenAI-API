from langchain_community.retrievers import BM25Retriever
from CreateVectorStore import langchain_document_list, langchain_chunker
from pathlib import Path

DOCUMENT_DIR  = Path('documents')
doc_list = langchain_document_list(DOCUMENT_DIR)
chunks = langchain_chunker(doc_list)

#create the bm25 retriever
bm25_retriever = BM25Retriever.from_documents(chunks)
bm25_retriever.k = 2

if __name__=='__main__':    
    question = "what is Krishna's Dexcom experience?"
    result = bm25_retriever.invoke(question)

    for doc in result:
        print(doc.page_content)
        print(doc.metadata)
        print('-'*50)