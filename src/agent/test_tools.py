from document_tools import list_documents
from document_tools import read_document
from document_tools import search_documents

print(list_documents())

# 2. Read a specific document
pages = read_document("resumeinpdf.pdf")
print(len(pages))
print(pages[0][:300])

# 3. Search document content
results = search_documents("Texas")
print(results)