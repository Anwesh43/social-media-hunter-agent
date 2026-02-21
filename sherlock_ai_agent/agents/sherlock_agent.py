from pydantic_ai  import Agent 
from tools.sherlock_search import searchUserNameFromSocialMedia
from dotenv import load_dotenv

load_dotenv()

agent = Agent(
    model = "ollama:qwen3:8b",
    system_prompt = "You are an expert social media hunter. You will be given user name search all the social media sites listing the user",
    tools = [searchUserNameFromSocialMedia]
)

async def streamSocilaMediaHunter(username : str):
    async with agent.run_stream(f"search for social media sites for this {username}") as result:
        async for token in result.stream_text(delta=True):
            print(token, end = "")
