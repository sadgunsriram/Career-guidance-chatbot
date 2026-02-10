 Career Guidance Chatbot
(LangGraph + LLM + Streamlit)
🔹 Project Name
AI-Powered Career Guidance Chatbot
🔹 Problem Statement
Students and fresh graduates often struggle to choose the right career path due to:
•	Lack of personalized guidance
•	Confusion about skills vs career roles
•	Generic advice from online resources
🔹 Solution
An AI-powered career guidance chatbot that:
•	Accepts text, PDF (resume), and image inputs
•	Extracts and analyzes user skills
•	Uses LangGraph-based AI agent reasoning
•	Provides personalized career recommendations

 
Detailed Workflow (Step-by-Step)
Step 1: User Interaction (Frontend)
The user interacts with the chatbot through a Streamlit-based web interface, where they can:
•	Enter profile details as text
•	Upload a resume PDF
Step 2: Input Processing
Based on user input:
•	Text Input → used directly
•	PDF Upload → text extracted using PyPDF
Step 3: LangGraph Agent Execution
The combined input is passed to a LangGraph-based AI agent.
LangGraph is used because:
•	It allows step-by-step reasoning
•	It provides explicit control flow
•	It supports decision-making and loops
 
Agent Nodes:
 Node 1: Profile Analysis
•	Extracts skills, education, strengths
•	Structures raw input into analyzable format
Node 2: Career Recommendation
•	Uses LLM to reason over analysis
•	Generates:
o	Best career role
o	Justification
o	Skill gaps
o	Learning roadmap
 Conditional Logic
•	Agent checks if recommendation is sufficient
•	Stops execution when output quality is achieved
Output Generation
The final output is a personalized career recommendation, including:
•	Recommended career role (e.g., AI Engineer, Data Analyst)
•	Reasoning behind recommendation
•	Skills to improve
•	Next learning steps
•	Suggested tools & technologies





Layer	Technology
Frontend	Streamlit
Backend	LangGraph
LLM	Gemini / OpenAI
PDF Parsing	PyPDF
Language	Python
Environment	VS Code

