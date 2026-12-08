from CreateVectorStore import vector_store

##
# Why we're doing this
# We're separating responsibilities:
# - Sentence Transformers: Converts text into numerical vectors.
# - LangChain adapter: Makes your existing model compatible with LangChain.
# - ChromaDB: Stores vectors, documents, metadata, and indexes them for retrieval.
##

question = "what is Krishna's Dexcom experience?"

###
# test retrieval from ChromaDB
###
results = vector_store.similarity_search_with_score(question,k=3)
for doc,score in results:
    print('score:', score)
    print(doc.page_content)
    print(doc.metadata)
    print('-'*50)

        

