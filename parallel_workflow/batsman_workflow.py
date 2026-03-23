from langgraph.graph import StateGraph, START, END
from typing import TypedDict  



class BatsmnState(TypedDict):
    runs: int
    balls: int
    fours: int
    sixes: int
    sr: float
    bpb: float
    boundary_percentage: float
    summary : str


def calculate_sr(state:BatsmnState)->BatsmnState:
    sr = (state["runs"]/state["balls"])*100
    return {"sr":sr}

def calculate_bpo(state:BatsmnState)->BatsmnState:
    bpb = state["balls"]/(state["fours"]+state["sixes"])
    

    return {"bpb":bpb}


def calculate_boundary_percentage(state:BatsmnState)->BatsmnState:
    boundary_percentage=(((state["fours"]*4)+(state["sixes"]*6))/state["runs"])*100
    
    return {"boundary_percentage":boundary_percentage}

def overall_summary(state:BatsmnState)->BatsmnState:
    summary = f"""
                Strike Rate - {state["sr"]} \n
                Balls per boundary - {state["bpb"]} \n 
                Boundary percentage - {state["boundary_percentage"]}
            """

    

    return {"summary":summary}

graph = StateGraph(BatsmnState)


#add node
graph.add_node ("calculate_sr",calculate_sr)
graph.add_node("calculate_bpb", calculate_bpo)
graph.add_node("calculate_boundary_percentage",calculate_boundary_percentage)
graph.add_node("overall_summary",overall_summary)

#add edges

graph.add_edge(START, "calculate_sr")
graph.add_edge(START,"calculate_bpb")
graph.add_edge(START,"calculate_boundary_percentage")

graph.add_edge("calculate_sr","overall_summary")
graph.add_edge("calculate_bpb","overall_summary")
graph.add_edge("calculate_boundary_percentage","overall_summary")

graph.add_edge("overall_summary",END)


# compile graph

parallel_workflow = graph.compile()

# crate initial state
initial_state = {
    "runs":100,
    "balls":50,
    "fours":6,
    "sixes":4,
}

# final output

final_output = parallel_workflow.invoke(initial_state)

print(final_output)