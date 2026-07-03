from app.agents.auditor import auditor

from app.agents.retriever import retrieve_policy


def test_auditor():

    state={}

    state = retrieve_policy(state)

    result = auditor(state)

    assert "result" in result
