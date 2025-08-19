
import os
import asyncio

from dotenv import load_dotenv
 # TAVILY_API_KEY는 .env에서 자동으로 로드됨
from openai import AsyncOpenAI
from agents import set_tracing_disabled
set_tracing_disabled(disabled=True)
from openai import OpenAI
from agents import Runner



load_dotenv()


client = OpenAI(
  base_url = "https://integrate.api.nvidia.com/v1",
  api_key = os.environ["NVIDIA_API_KEY"]
)


strawberry_prompt = """
How many 'r's in strawberry?
"""

response = client.responses.create(
  model="openai/gpt-oss-20b",
  input=[strawberry_prompt],
  reasoning={"effort" : "low"},
  max_output_tokens=4096,
  top_p=0.7,
  temperature=0.6,
  stream=True
)

reasoning_done = False

for chunk in response:
  if chunk.type == "response.reasoning_text.delta":
    print(chunk.delta, end="")
  elif chunk.type == "response.output_text.delta":
    if not reasoning_done:
      print("\n")
      reasoning_done = True
    print(chunk.delta, end="")

# 첫 번째 문제 출력 후 엔터 대기
input("\n\n계속하려면 엔터 키를 누르세요...")



math_prompt = """
The 9 members of a baseball team went to an ice cream parlor after their game. Each player had a singlescoop cone of chocolate, vanilla, or strawberry ice cream. At least one player chose each flavor, and the number of players who chose chocolate was greater than the number of players who chose vanilla, which was greater than the number of players who chose strawberry. Let $N$ be the number of different assignments of flavors to players that meet these conditions. Find the remainder when $N$ is divided by 1000.

Please provide your answer in boxed format.
"""

response = client.responses.create(
  model="openai/gpt-oss-20b",
  input=[math_prompt],
  reasoning={"effort" : "high"},
  max_output_tokens=16384,
  top_p=0.7,
  temperature=0.6,
  stream=True
)

reasoning_done = False

for chunk in response:
  if chunk.type == "response.reasoning_text.delta":
    print(chunk.delta, end="")
  elif chunk.type == "response.output_text.delta":
    if not reasoning_done:
      print("\n")
      reasoning_done = True
    print(chunk.delta, end="")

# 두 번째 문제 출력 후 엔터 대기
input("\n\n계속하려면 엔터 키를 누르세요...")





client = AsyncOpenAI(
  base_url = "https://integrate.api.nvidia.com/v1",
  api_key = os.environ["NVIDIA_API_KEY"]
)


from agents import function_tool
from tavily import TavilyClient

tavily_client = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])

@function_tool
async def search_web(query: str) -> str:
    """Search the web for the given query.

    Args:
      query: The query to search for.
    """
    print(f"[INFO] Searching: {query}")
    response = tavily_client.search(query)
    return "\n".join([f"{result.title}: {result.content}" for result in response.results])


from agents import Agent, OpenAIChatCompletionsModel

agent = Agent(
        name="Assistant",
        instructions="You're a helpful assistant. You respond in a format that is useful for Enterprise Executives.",
        model=OpenAIChatCompletionsModel(model="openai/gpt-oss-20b", openai_client=client),
        tools=[search_web],
)



async def run_agent():
  result = await Runner.run(agent, "Briefly describe the enterprise benefits of NVIDIA NIM. 200 words or less.")

  print(result.final_output)
  input("\n\n계속하려면 엔터 키를 누르세요...")

if __name__ == "__main__":
  asyncio.run(run_agent())


def main():
    print("Hello from nim-gpt-oss20b!")


if __name__ == "__main__":
    main()
