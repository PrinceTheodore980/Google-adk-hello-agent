from google.adk.agents import Agent

hello_agent = Agent(
    name="GreetingAgent",
    model="gemini-2.5-flash",
    description="A friendly assistant that greets the user.",
    instruction="First greet the user and then answer user questions politely"
)

root_agent = hello_agent
