from typing import TypedDict
from dotenv import load_dotenv
from langgraph.graph import StateGraph, END
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()

# Create LLM (AI Brain)
llm = ChatGoogleGenerativeAI(
    model="models/gemini-2.5-flash-lite",
    temperature=0.3
)

# Define Agent State (Shared Memory)
class CareerState(TypedDict):
    profile: str
    analysis: str
    recommendation: str

# Node 1: Analyze User Profile
def analyze_profile(state: CareerState) -> CareerState:
    print("🔍 Analyzing profile...")

    analysis = f"""
    Extract skills, education level, and strengths
    from the following profile:

    {state['profile']}
    """

    return {
        "profile": state["profile"],
        "analysis": analysis,
        "recommendation": ""
    }

# Node 2: Recommend Career (LLM Reasoning)

def recommend_career(state: CareerState) -> CareerState:
    print("🧠 Generating career recommendation...")

    prompt = f"""
    You are an AI career guidance expert.

    Skill Analysis:
    {state['analysis']}

    Based on this, recommend:
    - Best career role
    - Why this role fits
    - Skills to improve
    - Next learning steps
    """

    response = llm.invoke(prompt)

    return {
        "profile": state["profile"],
        "analysis": state["analysis"],
        "recommendation": response.content
    }

# Decision Logic: Stop or Continue

def should_continue(state: CareerState):
    # Stop once we have a detailed recommendation
    if len(state["recommendation"]) > 150:
        return END
    return "recommend"

# Build LangGraph

builder = StateGraph(CareerState)

builder.add_node("analyze", analyze_profile)
builder.add_node("recommend", recommend_career)

builder.set_entry_point("analyze")
builder.add_edge("analyze", "recommend")

builder.add_conditional_edges(
    "recommend",
    should_continue
)

graph = builder.compile()

# Run the Agent

if __name__ == "__main__":
    user_profile = """
    I am a B.Tech Computer Science graduate.
    I have strong Python skills, basic Machine Learning knowledge,
    experience with LangChain and LangGraph,
    and I am interested in AI Engineer roles.
    """

    result = graph.invoke({
        "profile": user_profile
    })

    print("\n🎯 FINAL CAREER RECOMMENDATION:\n")
    print(result["recommendation"])
