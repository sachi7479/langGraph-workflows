from langgraph.graph import StateGraph, START,END 
from langchain_groq import ChatGroq
from typing import TypedDict
from dotenv import load_dotenv

load_dotenv()


model = ChatGroq(
        # api_key=os.getenv("GROQ_API_KEY"),
        # model=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
        # temperature=0.1
        model = "llama-3.3-70b-versatile",
        temperature=0.7
        )


class LLMState(TypedDict):
    input_text: str
    output_text: str

def llm_qa(state : LLMState) -> LLMState:
    qn = state["input_text"]
    prompt = f'Answer the following question{qn}'
    ans = model.invoke(prompt).content
    state["output_text"] = ans
    return state




graph = StateGraph(LLMState)

# add node to your graph

graph.add_node("llm_qa", llm_qa)


# add edges to your graph
graph.add_edge(START, "llm_qa")
graph.add_edge("llm_qa", END)

simple_llm_seq_workflow =  graph.compile()

initial_state = {
    "input_text": "simple way to master langchain and langgraph"}


output_state = simple_llm_seq_workflow.invoke(initial_state)

print(output_state)
