from google.adk.agents import Agent
from google.adk.tools import google_search
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
import asyncio

root_agent = Agent(
    name="basic_search_agent",
    model="gemini-2.0-flash",
    description="Agent to answer questions using Google Search.",
    instruction="I can answer your questions by searching the internet. Just ask me anything!",
    # google_search is a pre-built tool which allows the agent to perform Google searches.
    tools=[google_search]
)

APP_NAME="basic_search_agent"
USER_ID="user1234"
SESSION_ID="1234"


async def main():
    session_service = InMemorySessionService()
    await session_service.create_session(app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID)
    runner = Runner(agent=root_agent, app_name=APP_NAME, session_service=session_service)

    content = types.Content(role='user', parts=[types.Part(text="What is the latest news on AI?")])

    events = runner.run_async(user_id=USER_ID, session_id=SESSION_ID, new_message=content)
    final_text = None
    async for event in events:
        if event.is_final_response():
            final_text = event.content.parts[0].text
            break
    print(final_text)

if __name__ == "__main__":
    asyncio.run(main())