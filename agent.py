import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from langchain_community.tools import DuckDuckGoSearchRun

# 1. Load your .env file
load_dotenv()

# 2. Instantiate the web search tool
web_search_tool = DuckDuckGoSearchRun()

# 3. Put your tool in a list
tools = [web_search_tool]

# 4. Initialize the model
llm = ChatGroq(model="llama-3.3-70b-versatile")

# 5. Create the Agent by combining the LLM and the tool
agent_executor = create_react_agent(llm, tools)

print("Agent started! Type 'quit' to exit.\n")
print("Try asking me: 'What are the top news headlines today?' or 'Who won the latest Super Bowl?'\n")

# 6. Continuous agent loop
while True:
    user_input = input("You: ")
    
    if user_input.lower() == 'quit':
        print("AI: Goodbye!")
        break
        
    if not user_input.strip():
        continue
        
    # Send your message to the agent executor
    response = agent_executor.invoke({"messages": [("user", user_input)]})
    
    # Extract and print the final answer
    final_reply = response["messages"][-1].content
    print(f"AI: {final_reply}\n")