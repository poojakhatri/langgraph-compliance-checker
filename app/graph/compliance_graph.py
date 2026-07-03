from langgraph.graph import StateGraph

from typing import TypedDict

from app.agents.retriever import retrieve_policy
from app.agents.auditor import auditor


class GraphState(TypedDict):

    policies:list

    result:str


builder = StateGraph(GraphState)


builder.add_node(

"retrieve",

retrieve_policy

)

builder.add_node(

"auditor",

auditor

)

builder.set_entry_point(

"retrieve"

)

builder.add_edge(

"retrieve",

"auditor"

)

builder.set_finish_point(

"auditor"

)

graph = builder.compile()
