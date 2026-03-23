from langgraph.graph import StateGraph , START, END
from typing import TypedDict

class BMIState(TypedDict):
    weight_kg: float
    height_m: float
    bmi: float
    category: str


def calculate_bmi(state: BMIState) -> BMIState:
    weight = state["weight_kg"]
    height = state["height_m"]
    bmi = weight / (height ** 2)
    state["bmi"] = round(bmi, 2)
    return state

def label_bmi(state: BMIState) -> BMIState:
    bmi = state["bmi"]
    if bmi < 18.5:
        state["category"] = "Underweight"
    elif 18.5 <= bmi < 24.9:
        state["category"] = "Normal weight"
    elif 25 <= bmi < 29.9:
        state["category"] = "Overweight"
    else:
        state["category"] = "Obesity"
    return state

graph = StateGraph(BMIState)

# add node to your graph
graph.add_node("calculate_bmi",calculate_bmi)
graph.add_node("label_bmi",label_bmi)


# add edges to your graph
graph.add_edge(START, "calculate_bmi")
graph.add_edge("calculate_bmi", "label_bmi")
graph.add_edge("label_bmi", END)


# compile the graph 
bmi_seq_workflow = graph.compile()

# execute the graph
initial_state = {
    "weight_kg": 85,
    "height_m": 1.75
}
final_state = bmi_seq_workflow.invoke(initial_state)
print(bmi_seq_workflow.get_graph().nodes)
print(final_state)