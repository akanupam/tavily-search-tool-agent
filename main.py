from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_tavily import TavilySearch
from langchain_google_genai import ChatGoogleGenerativeAI

from dotenv import load_dotenv
load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

class State(TypedDict):
    messages: Annotated[list, add_messages]

def get_tools():
    return [
        TavilySearch(max_results=3, search_depth = "advanced")
    ]

def llm_node(state: State):
    tools = get_tools()
    llm_with_tools = llm.bind_tools(tools)
    response = llm_with_tools.invoke(state["messages"])
    return {"messages":response}


def tools_node(state: State):
    tools = get_tools()
    tool_registry = {tool.name: tool for tool in tools}
    last_message = state["messages"][-1]
    tool_messages = []

    for tool_call in last_message.tool_calls:
        tool = tool_registry[tool_call["name"]]
        result = tool.invoke(tool_call["args"])
        
        # Send the result back to the agent
        tool_messages.append(ToolMessage(
            content=str(result),
            tool_call_id=tool_call["id"]
        ))
    
    return {"messages": tool_messages}

def should_continue(state: State):
    last_message = state["messages"][-1]
    
    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        return "tools"  
    return END

def create_agent():
    graph = StateGraph(State)
    
    graph.add_node("llm", llm_node)
    graph.add_node("tools", tools_node)

    graph.set_entry_point("llm")
    graph.add_conditional_edges("llm", should_continue, {"tools": "tools", END:END})
    graph.add_edge("tools","llm")

    return graph.compile()


query = input("Ask your query...")
agent = create_agent()
initial_state = {
    "messages": [
        SystemMessage(content="You are a helpful assistant with access to web search. Use the search tool when you need current information."),
        HumanMessage(content=query)
    ]
}

result = agent.invoke(initial_state)
print(result["messages"][-1].content)


