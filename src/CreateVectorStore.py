from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from pypdf import PdfReader
from pathlib import Path
import string # for checking weird symbols in pdf; best to do microsft print to pdf for all pdf files
# imports for embedding
from langchain_core.embeddings import Embeddings # subclass for implementing own embedding
from sentence_transformers import SentenceTransformer
# Generate stable IDs for your chunks
import uuid
# Chroma vector database
from langchain_chroma import Chroma

model = SentenceTransformer('all-MiniLM-L6-v2')

DOCUMENT_DIR  = Path('documents')

def langchain_document_list(Documentdirectory):
    document_list = []
    for item in DOCUMENT_DIR.glob('*.pdf'):
        reader = PdfReader(item)
        for page_num, page in enumerate(reader.pages):
            page_number = page_num+1
            document_list.append(
                Document(
                    page_content=page.extract_text() or "",
                    metadata={"source": item.name, "page": page_number},
                )
            )
    return document_list

def langchain_chunker(list_of_langchain_documents):
    #split all pages into chunks in one call
    splitter = RecursiveCharacterTextSplitter(
        chunk_size = 3000,
        chunk_overlap = 600,
        add_start_index = True, # adds start index to each chunks metadata
    )
    chunks = splitter.split_documents(list_of_langchain_documents)
    return chunks

# splitter = RecursiveCharacterTextSplitter(
#     chunk_size = 3000,
#     chunk_overlap = 600,
#     add_start_index = True, # adds start index to each chunks metadata
# )


# doc_list = langchain_document_list(DOCUMENT_DIR)
# chunks = langchain_chunker(doc_list)
# chunks = splitter.split_documents(doc_list)
# print(f'{len(chunks)} number of chunks')  # 21
# print(f'chunk type {type(chunks[0])}\n')  # chunk type <class 'langchain_core.documents.base.Document'>

# print(f'first chunk {chunks[0]}\n')  # metadata={'source': 'Krishna_Desaboina.pdf', 'page': 1, 'start_index': 0}
# print(f'second chunk {chunks[1]}\n') # metadata={'source': 'Krishna_Desaboina.pdf', 'page': 1, 'start_index': 2444}
# print(f'third chunk {chunks[2]}\n')  # metadata={'source': 'Krishna_Desaboina.pdf', 'page': 1, 'start_index': 4814}
# chunks = langchain_chunker(doc_list)
# print(len(chunks), chunks[0])

##
# Why we're doing this
# We're separating responsibilities:
# - Sentence Transformers: Converts text into numerical vectors.
# - LangChain adapter: Makes your existing model compatible with LangChain.
# - ChromaDB: Stores vectors, documents, metadata, and indexes them for retrieval.
# Once you've implemented the adapter, we'll use Chroma.from_documents() to embed all 21 chunks, index them, and persist the database locally.
##

class MyEmbeddings(Embeddings):   # <- this line "subclasses" Embeddings
    def __init__(self, model):
        self.model = model

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        # Used when indexing documents into a vector store
        return [self.model.encode(t).tolist() for t in texts]

    def embed_query(self, text: str) -> list[float]:
        # Used when searching the vector store
        return self.model.encode(text).tolist()
# Pass deterministic IDs when adding documents, and reuse the same collection across runs 
# — then Chroma updates existing records instead of inserting copies.
# Derive the ID from the content (and source) so the same chunk always produces the same ID:
def stable_id(source, text, chunk_offset):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, source + text + str(chunk_offset)))

# Deterministic ids; re-running updates the existing records instead of duplicating
def gen_ids(list_langchain_docobj):
    ids = []
    for chunk in list_langchain_docobj:
        source = chunk.metadata.get('source', "")
        text   = chunk.page_content
        chunk_offset = chunk.metadata.get('start_index')
        ids.append(stable_id(source,text,chunk_offset))
    return ids

###
# when importing functions from this program elsewhere, to stop this program from 
# running we should use < if __name__ = '__main__': >
###

# question = "what is sayantan's data science experience?"
local_embeddings = MyEmbeddings(model)

# texts_list = [chunk.page_content for chunk in chunks]
# print(len(texts_list)) #21
# print(texts_list[0]) #Krishna Sai Desaboina | Page 1
###
# test embedding
###
# embedding = h.embed_documents(texts_list)
# print(type(embedding[0]))
# embdq = h.embed_query(question)
# print(type(embdq))
# print('chunks',len(embedding))  # chunks 21
# print('embedding dims',len(embedding[0]))  # embedding dim 384        
# chunk type <class 'langchain_core.documents.base.Document'>

###
# Step 3 — Create and persist the Chroma vector database
# Now we'll take your existing chunks (21 Document objects) and index them in Chroma.
# Chroma will handle:
# - Calling your MyEmbeddings.embed_documents() method.
# - Storing the vectors.
# - Storing chunk text.
# - Storing metadata.
# - Creating the vector index.
###

# # Create the vector store and connect to the persisted collection
vector_store = Chroma(
    embedding_function= local_embeddings,
    collection_name="resume_collection",
    persist_directory="./chroma_langchain_db"
)



if __name__ == '__main__':
    doc_list = langchain_document_list(DOCUMENT_DIR)
    chunks = langchain_chunker(doc_list)
    vector_store.add_documents(documents=chunks)

    # vector_store.add_documents(documents=chunks,ids = gen_ids(chunks))
    # verify the counts
    # data = vector_store.get()
    # print("Chunks:", len(data['documents']))
    # print("ids:", len(data['ids']))

    print(vector_store._collection.count())  # 13 this is correct # this was wrong 21

###
# test retrieval from ChromaDB
###
# results = vector_store.similarity_search_with_score(question, k=3)
# for doc,score in results:
#     print('score:', score)
#     print(doc.page_content)
#     print(doc.metadata)
#     print('-'*50)

# to check for weird characters when extracting text from pdf using pypdf
# {'–', 'Ʃ', 'ƫ', 'Ņ', 'ﬀ', 'ﬁ', 'ﬄ', 'ƞ', '•', 'ﬂ', 'Ō', 'Ɵ'}
def weird_strings(document_list):
    weird = set()
    for document in document_list:
        weird.update(c for c in document.page_content if c not in string.printable)
    return weird

# document_list = langchain_document_list(DOCUMENT_DIR)
# weird_set = weird_strings(document_list)
# print(weird_set)
# print(len(document_list))
# print('\n')
# print(document_list[0].page_content)

        

