"""Optional advisory-only workflow; no write or approval authority. Untested."""
from typing import TypedDict
def build():
    from langgraph.graph import StateGraph, START, END
    class State(TypedDict):
        risk: float
        recommendation: str
    def recommend(s):
        return {"recommendation":"Qualified human review recommended" if s["risk"]>=0.65 else "Routine review recommended"}
    g=StateGraph(State);g.add_node("recommend",recommend);g.add_edge(START,"recommend");g.add_edge("recommend",END)
    return g.compile()
