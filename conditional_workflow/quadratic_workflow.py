from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Literal


class QuadraticSolution(TypedDict):
    a:int
    b:int
    c:int

    equation: str
    discriminant: float
    result : str



def show_equation(state:QuadraticSolution)->QuadraticSolution:

    equation = f'{state["a"]}x2{state["b"]}x{state["c"]}'
    return {'equation':equation}

def calculate_discriminant(state:QuadraticSolution)->QuadraticSolution:
    
    discriminant = state["b"]**2 - (4*state["a"]*state["c"])
    return {'discriminant': discriminant}

def real_roots(state: QuadraticSolution)->QuadraticSolution:
    
    root1 = (-state["b"] + state["discriminant"]**0.5)/(2*state["a"])
    root2 = (-state["b"] - state["discriminant"]**0.5)/(2*state["a"])
    result = f'The roots are {root1} and {root2}'
    return {'result': result}

def repeated_roots(state: QuadraticSolution)->QuadraticSolution:

    root = (-state["b"])/(2*state["a"])
    result = f'Only repeating root is {root}'
    return {'result': result}

def no_real_roots(state: QuadraticSolution)->QuadraticSolution:

    result = f'No real roots'
    return {'result': result}
def check_condition(state: QuadraticSolution) -> Literal["real_roots", "repeated_roots", "no_real_roots"]:

    if state['discriminant'] > 0:
        return "real_roots"
    elif state['discriminant'] == 0:
        return "repeated_roots"
    else:
        return "no_real_roots"
    

graph = StateGraph(QuadraticSolution)


# add nodes
graph.add_node("show_equation", show_equation)
graph.add_node("calculate_discriminant",calculate_discriminant)
graph.add_node("real_roots", real_roots)
graph.add_node("repeated_roots", repeated_roots)
graph.add_node("no_real_roots", no_real_roots)

# add edges

graph.add_edge(START,"show_equation")
graph.add_edge("show_equation","calculate_discriminant")



graph.add_conditional_edges("calculate_discriminant",check_condition)

graph.add_edge("real_roots",END)
graph.add_edge("repeated_roots",END)
graph.add_edge("no_real_roots",END)


# compile

quad_conditional_workflow = graph.compile()

# initial state
initial_state = {
    'a': 4, 
    'b': -4,
    'c': 2
}

# invoke
final_output = quad_conditional_workflow.invoke(initial_state)
print(final_output)