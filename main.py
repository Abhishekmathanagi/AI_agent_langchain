from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_classic.agents import AgentExecutor,create_react_agent
from langchain_core.tools import tool
from langchain_core.prompts import PromptTemplate
from tools import search_tool
import os
import requests
load_dotenv()

@tool
def check_whether(city:str)->str:
    """this function fetchs down the whether dataof given city"""
    
    api_key=os.getenv("WEATHERSTACK_API_KEY")
    url = f"https://api.weatherstack.com/current?access_key=ec4fe9165ab53b764350f73e691568a1={city}"
    
    response=requests.get(url)
    return response.json()
    
    
    
llm=ChatOpenAI(model="gpt-4o-mini")
prompt = PromptTemplate.from_template("""
Answer the following questions as best you can.

You have access to these tools:

{tools}

Use this format:

Question: {input}
Thought: Think about what to do
Action: The action to take, must be one of [{tool_names}]
Action Input: Input for the action
Observation: Result of the action
... (repeat Thought/Action/Action Input/Observation as needed)
Thought: I now know the final answer
Final Answer: Give the final answer

Begin!

Question: {input}
{agent_scratchpad}
""")

agent=create_react_agent(
    llm=llm,
    tools=[search_tool,check_whether],
    prompt=prompt
)

agent_executor=AgentExecutor(
    agent=agent,
    tools=[search_tool,check_whether],
    verbose=True
)
response=agent_executor.invoke({"input":"what is the captial of telangana,then find its current whether conditions"})
print(response)