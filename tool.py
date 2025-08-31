from agents import Agent, Runner, function_tool
from main import config
import os
from dotenv import load_dotenv
import requests

load_dotenv()
weather_api_key = os.getenv("WEATHER_API_KEY")

@function_tool
def get_weather(city: str) -> str:
        response = requests.get(
            f"http://api.weatherapi.com/v1/current.json?key={weather_api_key}&q={city}"
        )
        data = response.json()
        return f"The weather in {city} is {data['current']['temp_c']}℃ with {data['current']['condition']['text']}."
agent = Agent(
    name="Weather Assistant",
    instructions="You are a helpful assistant. Your task is to assist the user with their queries.",
    tools=[get_weather],
)

result = Runner.run_sync(
    agent,
    "what is current weather in Dubai?",
    run_config=config
)

print(result.final_output)

