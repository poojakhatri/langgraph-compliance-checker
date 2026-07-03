from app.vectorstore.chroma_store import retriever
from app.data.regulations import REGULATION


def retrieve_policy(state):


    docs = retriever.invoke(

        REGULATION["text"]

    )

    state["policies"]=docs

    return state
