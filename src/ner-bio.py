from pathlib import Path
from pypdf import PdfReader
from langchain_core.documents import Document
DOCUMENT_DIR  = Path('documents')

def langchain_document_list(Documentdirectory):
    document_list = []
    for pdf_file in DOCUMENT_DIR.glob('*.pdf'):
            reader = PdfReader(pdf_file)
            for page_num, page in enumerate(reader.pages):
                page_number = page_num+1
                document_list.append(
                    Document(page_content=page.extract_text(),metadata=metadata)
                )
    return document_list

# doc_list = langchain_document_list(DOCUMENT_DIR)
# for doc in doc_list:
#     print(doc.metadata)
#     print(doc.page_content[:300])

langchain_document_list(DOCUMENT_DIR)




# import spacy

# nlp = spacy.load("en_core_web_sm")

# def extract_entities(text):
#     doc = nlp(text)

#     entities = {
#         "persons": [],
#         "organizations": []
#     }

#     for ent in doc.ents:
#         if ent.label_ == "PERSON":
#             entities["persons"].append(ent.text)

#         elif ent.label_ == "ORG":
#             entities["organizations"].append(ent.text)

#     return entities

# # from src.ner_extraction import extract_entities

# text = """
# Krishna Sai Desaboina worked at Rivian as a Lead AI/ML Architect.
# """

# print(extract_entities(text))