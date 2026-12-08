import pickle
from pypdf import PdfReader

#file
file = r"C:\Users\Sayantan Paul\all_my_folders\rag-learning\documents\resumeinpdf.pdf"
#Load pdf
reader = PdfReader(file)

document_text = []
for page in reader.pages:
    document_text.append(page.extract_text())

def chunk_text(listoftexts, chunk_size, overlap):
    chunks = []
    start = 0
    if overlap >= chunk_size:
        raise ValueError("overlap  <  chunk_size")
    else:
        while start < len(listoftexts):
            end = start + chunk_size
            chunk = listoftexts[start:end]
            chunks.append(chunk)
            start = start + chunk_size - overlap
        return chunks
def create_chunks(listoftexts, chunk_size, overlap, source):
    chunks = []
    unique_chunk_id_counter = 0  
    for page_num, page_text in enumerate(listoftexts):
        page_number = page_num + 1
        page_chunks = chunk_text(page_text,chunk_size,overlap)
        for chunk in page_chunks:
            chunk_data = {
                'text': chunk,
                'page': page_number,
                'chunk_id': unique_chunk_id_counter,
                'source': source
            }
            chunks.append(chunk_data)
            unique_chunk_id_counter+=1
    return chunks # list of chunk_data dictionaries

chunks = create_chunks(document_text,3000,2500,'resumeinpdf')
print('total chunks',len(chunks))


from sentence_transformers import SentenceTransformer
model = SentenceTransformer('all-MiniLM-L6-v2')

def embedding_chunks(model,listofchunkdicts):
    for chunkdict in listofchunkdicts:
        text = chunkdict['text']
        embedding = model.encode(text)
        chunkdict['embedding'] = embedding
    return listofchunkdicts

listofchunkdicts = embedding_chunks(model,chunks)

# print(listofchunkdicts[0].keys())
# print(listofchunkdicts[0]['embedding'].shape)

###
# Saving the list of chunk dictionaries with their embeddings 
# Python's pickle module can serialize a dictionary containing a mixture of strings, numbers, lists, and NumPy arrays into a single file. It preserves the data types and structure, including the actual numerical values of your embedding arrays.
###
with open('listofchunkdicts.pkl','wb') as file:
    pickle.dump(listofchunkdicts, file)