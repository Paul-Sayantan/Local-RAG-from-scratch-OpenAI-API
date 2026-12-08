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
from terms_doc_tool import terms_doc_rag

load_dotenv()

DOCUMENT_DIR  = Path('documents')

# if __name__=='__main__':

research_instructions = """
    You are a Terms and Conditions analysis assistant.

The only tool available to you is the terms_doc_rag tool. 
Use the terms_doc_rag tool whenever answering questions about user obligations, privacy risks, billing terms, data ownership, and legal rights.

Answer only using the retrieved document context.
If information is unavailable, say you don't know.

Do not invent information or provide formal legal advice.

When answering:
- Include the document filename and page number when available.
- Follow the formatting and analysis rules defined in the active skill.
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
    tools=[terms_doc_rag],
    system_prompt=research_instructions,
    backend=backend,          # required for disk-based skills
    skills=["/skills/"],      # forward slashes, relative to root_dir
)

result = agent.invoke({"messages": [{
    "role": "user",
    "content":"Is there any potential danger to signing off on this document?"}]})

# Print the agent's response
print(result["messages"][-1].content)

