from app.agents.retriever import retrieve_policy


def test_retrieve():

    state={}

    result = retrieve_policy(state)

    assert "policies" in result
