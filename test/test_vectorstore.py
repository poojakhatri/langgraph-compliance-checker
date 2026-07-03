from app.vectorstore.chroma_store import retriever


def test_vector():

    docs = retriever.invoke(

        "social media"

    )

    assert len(docs)>0
