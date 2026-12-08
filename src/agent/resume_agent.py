from pathlib import Path
from pypdf import PdfReader

from dotenv import load_dotenv

from deepagents import  create_deep_agent
# The skill isn't loading because you didn't pass a backend. 
# The default backend is StateBackend, which stores files in 
# LangGraph agent state — it never reads your disk, 
# so skills=["./skills/"] finds nothing.
# To load skills from disk you need a FilesystemBackend 
# rooted at your project, with the skills path relative 
# to that root using forward slashes
from deepagents.backends.filesystem import FilesystemBackend
import os
from langchain_openai import ChatOpenAI

load_dotenv()

DOCUMENT_DIR  = Path('documents')

# tools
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

if __name__=='__main__':

    research_instructions = """You are an expert document research assistant.

    Your job is to answer questions using the PDF documents
    available in the documents directory.

    Follow this workflow:

    1. Call list_documents to identify available PDF documents.
    2. Use search_documents to find information relevant to the question.
    3. If more context is needed, use read_document to inspect
    the relevant document.
    4. Base your answer only on information found in the documents.
    5. Do not guess or invent information.
    6. If the information is not available, clearly say so.

    When answering:
    - Include the document filename.
    - Include the page number when available.
    - Give a concise explanation supported by document evidence.
    """

    backend = FilesystemBackend(root_dir=r"C:\Users\Sayantan Paul\all_my_folders\rag-learning")
    model = ChatOpenAI(
        model="nvidia/nemotron-3-ultra-550b-a55b:free",  # preserved from your string
        api_key=os.environ["OPENAI_API_KEY"],          # your existing env var name
        base_url=os.environ["OPENAI_BASE_URL"],        # your existing env var name
        use_responses_api=False,                # important, see below
    )

    agent = create_deep_agent(
        model=model,#"openai:gpt-4o-mini",
        tools=[list_documents,read_document,search_documents],
        system_prompt=research_instructions,
        backend=backend,          # required for disk-based skills
        skills=["/skills/"],      # forward slashes, relative to root_dir
    )

    result = agent.invoke({"messages": [{"role": "user", "content":"Compare the employment history of Krishna and Sayantan and identify their Data Science experience."}]})

    # Print the agent's response
    print(result["messages"][-1].content)

