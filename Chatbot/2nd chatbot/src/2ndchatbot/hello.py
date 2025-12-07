import os
import asyncio
from agents import Agent,OpenAIChatCompletionsModel,Runner,function_tool,set_tracing_disabled
from openai import AsyncOpenAI
# from agents import dotenv
from dotenv import load_dotenv

import requests
load_dotenv()

gemini_api_key=os.getenv("GEMINI_API_KEY")
print(gemini_api_key)
set_tracing_disabled(disabled=True)


client=AsyncOpenAI(
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    api_key=gemini_api_key

)

@function_tool
def get_weather(city:str)->str:
    """
    Get the current weather for a given city.
    """
    result=requests.get(f"http://api.weatherapi.com/v1/current.json?key=8e3aca2b91dc4342a1162608252604&q={city}")
    data=result.json()
    return f"The current weather in {city} is {data['current']['temp_c']}°C with {data['current']['condition']['text']}."


model=OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=client,
)

agent:Agent=Agent(
    name="Weather Agent",
    instructions="You are a weather agent. You can provide weather information and forecasts.",
    model=model,
    tools=[get_weather]
)

result= Runner.run_sync(agent, "What's the weather like in Islamabad?")
def run(message:str)->str:
    print("Run message",message)
    result=Runner.run_sync(
        agent,
        f"{message}?",  
    )
    return result.final_output
# print(result.final_output)