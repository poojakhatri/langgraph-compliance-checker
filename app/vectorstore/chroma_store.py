from langchain_chroma import Chroma

from langchain_ollama import OllamaEmbeddings

from langchain_core.documents import Document

from app.data.policies import policies


embedding = OllamaEmbeddings(

model="nomic-embed-text"

)

docs=[]

for p in policies:

    docs.append(

        Document(

            page_content=p["text"],

            metadata={

                "id":p["id"],

                "section":p["section"]

            }

        )

    )

vector_db = Chroma.from_documents(

documents=docs,

embedding=embedding,

collection_name="compliance"

)

retriever = vector_db.as_retriever(

search_kwargs={"k":3}

)
