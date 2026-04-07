from langgraph.graph import StateGraph , END
from typing import TypedDict,List
from voice.SpeachToText import stt
from core.base_agent import base_agent
from voice.TextToSpeach import speak

class GraphState(TypedDict):
    user_query: str
    response: str
    speaking_time: int

def listner(state):
    """ it listnes to user audio and transcribe it """
    print("listning for next 10 seconds")
    state["speaking_time"] = 5
    transcript = stt(state["speaking_time"])
    state["user_query"] = transcript
    print(f"you asked: {transcript}")
    return state

def llm_output(state):
    """it takes the user input and returns the llm output"""

    response = base_agent(state["user_query"])
    state["response"]=response
    print(f"Maruti: {response}")
    return state

def voice_output(state):
    response= state["response"]
    speak(response)
    return state


def conditonal_exit(state):
    query = state["user_query"].lower()

    if "exit" in query:
        return "exit"
    else:
        return "listner"

def ending(state):
    state["response"] = "Thanks for chatting with Maruti!"
    return state

workflow = StateGraph(GraphState)

workflow.add_node("listner",listner)
workflow.add_node("llmoutput",llm_output)
workflow.add_node("ending",ending)
workflow.add_node("speak", voice_output)



workflow.set_entry_point("listner")

workflow.add_conditional_edges(
    "listner",
    conditonal_exit,
    {
        "exit": "ending",
        "listner": "llmoutput"
    }
)

workflow.add_edge("llmoutput", "speak")
workflow.add_edge("speak", "listner")
workflow.add_edge("ending",END)

app = workflow.compile()

def run_graph():
    state ={}
    result = app.invoke(state)
    return result["response"]

run_graph()