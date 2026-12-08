from pathlib import Path
from pypdf import PdfReader

from dotenv import load_dotenv
from deepagents import  create_deep_agent
from deepagents.backends.filesystem import FilesystemBackend
import os
from langchain_openai import ChatOpenAI
from rag_tool import resume_rag

# if __name__=='__main__':
load_dotenv()
DOCUMENT_DIR  = Path('documents')

research_instructions = """
You are a resume analysis assistant.

Use the resume_rag tool whenever answering questions
about professional experience, education, skills, and projects.

Answer only using the retrieved resume context.
If information is unavailable, say you don't know.

Do not invent information.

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
    tools=[resume_rag],
    system_prompt=research_instructions,
    backend=backend,
)

result = agent.invoke({"messages": [{"role": "user", "content":"Compare the employment history of Krishna and Sayantan and identify their Data Science experience."}]})

# Print the agent's response
print(result["messages"][-1].content)

