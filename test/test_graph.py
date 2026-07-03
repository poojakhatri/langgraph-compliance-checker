from app.graph.compliance_graph import graph


def test_graph():

    result = graph.invoke({})

    assert "result" in result
