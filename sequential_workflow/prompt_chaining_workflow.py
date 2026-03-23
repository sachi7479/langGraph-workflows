from langgraph.graph import StateGraph, START,END
from langchain_groq import ChatGroq
from typing import TypedDict
from dotenv import load_dotenv

load_dotenv()



model = ChatGroq(
        model = "llama-3.3-70b-versatile",
        temperature=0.7)




class BlogState(TypedDict):
    title: str
    outline: str
    content: str


def create_outline(state: BlogState) -> BlogState:

    title = state["title"]
    prompt = f"Generate a detailed outline for a blog on the topic -{title}"
    outline = model.invoke(prompt).content
    state["outline"] = outline
    return state

def create_blog(state:BlogState)->BlogState:
    title = state["title"]
    outline = state["outline"]
    prompt = f"write a detailed blog on the title - {title} using the following outline \n {outline}"
    content = model.invoke(prompt).content
    state["content"] = content
    return state

graph = StateGraph(BlogState)


# add nodes
graph.add_node("create_outline",create_outline)
graph.add_node("create_blog",create_blog)

# add edges

graph.add_edge(START,"create_outline")
graph.add_edge("create_outline","create_blog")
graph.add_edge("create_blog",END)


prompt_chain_seq_flow = graph.compile()

initial_input = {"title": "How to Master Langchain and Langgraph"}

final_output = prompt_chain_seq_flow.invoke(initial_input)

print(final_output['outline'])


