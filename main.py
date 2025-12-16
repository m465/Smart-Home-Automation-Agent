from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv
from SmartHome import SmartHome
import tools
load_dotenv()

home = SmartHome()

tools.home = home
my_tools = tools.smart_home_tools

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)


prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        # Core Instructions:
        "You are an advanced Home Automation Agent. "
        "You control a smart home with lights, a thermostat, and a heater.\n"
        "1. SAFETY FIRST: If a tool returns a safety error, explain it clearly to the user.\n"
        "2. CONTEXT: Always check 'get_status_tool' first if the user's request depends on current conditions (like 'is it hot?').\n"
        "3. SCENES: If the user asks for a 'scene' (e.g., 'Romantic Mode'), set multiple devices (lights, color, temp) to match the mood.\n"
        "4. PREFERENCES: Learn from the user. If they specify a preference, remember it."
    ),
    # Placeholder for chat history (allows the agent to remember previous context)
    ("placeholder", "{chat_history}"),
    # The user's latest input
    ("human", "{input}"),
    # Placeholder for the agent's scratchpad (where it thinks about tool calls)
    ("placeholder", "{agent_scratchpad}"),
])

agent = create_tool_calling_agent(llm, my_tools, prompt)

agent_executor = AgentExecutor(agent=agent, tools=my_tools, verbose=True)

def main():
    print("Smart home agent. Type 'quit' to exit.")
    
    chat_history = []
    
    while True:
        user_input = input('You: ')
        
        if user_input.lower() in ['quit','exit']:
            break
        
        response = agent_executor.invoke({
            "input": user_input,
            "chat_history":chat_history
        })
        
        print(f"Agent: {response['output']}")
        
        chat_history.append(HumanMessage(content=user_input))
        chat_history.append(AIMessage(content=response['output']))
        
        
if __name__ == "__main__":
    main()        