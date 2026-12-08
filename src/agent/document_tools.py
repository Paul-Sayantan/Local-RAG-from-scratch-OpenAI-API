from pathlib import Path
from pypdf import PdfReader

DOCUMENT_DIR  = Path('documents')

# The agent needs to know which documents are available before it can read them.
def list_documents():
    """
    List all PDF documents available in the documents directory.

    Use this tool when you need to identify available documents
    before reading or searching their contents.

    Returns:
        list[str]: A list of filenames for all available PDF documents.
    """
    filename_list = []
    for item in list(DOCUMENT_DIR.glob('*.pdf')):
        filename_list.append(item.name)
    return filename_list


###
# Now the agent needs to read the contents of a selected PDF.
###
def read_document(filename):
    """
    Read a PDF document and extract its text page by page.

    Use this tool when you need to read the full contents of a specific
    document or inspect its contents in detail.

    Args:
        filename (str): Name of the PDF document to read.

    Returns:
        list[str]: A list containing the extracted text from each page.
    """
    pdf_file = DOCUMENT_DIR/filename
     
    if not pdf_file.exists():
        raise FileNotFoundError(f'Document not found {filename}') 
        
    reader = PdfReader(pdf_file)
    pages_list=[]
    for page in reader.pages:
        pages_list.append(page.extract_text())
    return pages_list

###
# Now we want the agent to search document content without requiring you 
# to manually chunk, embed, and retrieve it.
###
def search_documents(query,filename=None):
    """
    Search PDF documents for relevant text matching a query.

    Use this tool when you need to find specific information, facts,
    keywords, or relevant sections within one or more documents.
    If a filename is provided, search only that document.
    Otherwise, search all available PDF documents.

    Args:
        query (str): Text or keywords to search for.
        filename (str, optional): Name of a specific PDF to search.
            If omitted, searches all available documents.

    Returns:
        list[dict]: Matching pages containing the filename,
        page number, and extracted text. Returns an empty list
        if no matches are found.
    """
    if filename:
        documents = [filename]
    else:
        documents = list_documents()
    match_list = []
    for document in documents:
        pages_list = read_document(document)
        for page_num, text in enumerate(pages_list):
            page_number = page_num + 1
            if query.lower() in text.lower():
                match_dict = {
                    "filename": document,
                    "page_number": page_number,
                    "text": text
                }
                match_list.append(match_dict)
    return match_list

