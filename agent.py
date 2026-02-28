import asyncio
import os
from dotenv import load_dotenv

from vision_agents.core.agents import Agent
from vision_agents.core.edge.types import User
from vision_agents.plugins import getstream, gemini, deepgram, elevenlabs

# ---------------------------------------------------
# LOAD ENV VARIABLES
# ---------------------------------------------------
load_dotenv()


async def main():
    print("🚀 Starting Vision Mentor Agent...")
    print("=" * 60)

    # ---------------------------------------------------
    # STREAM EDGE (WebRTC connection)
    # ---------------------------------------------------
    edge = getstream.Edge(
        api_key=os.getenv("STREAM_API_KEY"),
        api_secret=os.getenv("STREAM_API_SECRET"),
    )

    # ---------------------------------------------------
    # AI MODELS
    # ---------------------------------------------------
    llm = gemini.LLM(
        api_key=os.getenv("GEMINI_API_KEY"),
        model="gemini-1.5-pro",
    )

    stt = deepgram.STT(
        api_key=os.getenv("DEEPGRAM_API_KEY"),
    )

    tts = elevenlabs.TTS(
        api_key=os.getenv("ELEVENLABS_API_KEY"),
        voice_id="21m00Tcm4TlvDq8ikWAM",  # Aria voice
    )

    # ---------------------------------------------------
    # CREATE AGENT
    # ---------------------------------------------------
    agent = Agent(
        edge=edge,
        agent_user=User(
            id="mentor-001",
            name="Vision Mentor"
        ),
        instructions="""
You are an AI coding mentor.

Speak naturally with the user.
Give short and clear explanations.
Help debug and explain programming problems.
""",
        llm=llm,
        stt=stt,
        tts=tts,
    )

    print("✅ Agent initialized")

    # ---------------------------------------------------
    # REGISTER AGENT USER
    # ---------------------------------------------------
    await agent.create_user()
    print("👤 Agent user created")

    # ---------------------------------------------------
    # CREATE CALL
    # ---------------------------------------------------
    call = await agent.create_call(
        call_type="default",
        call_id="mentor-session-001",
    )

    print(f"📞 Call created: {call.id}")

    # Generate join link
    demo_url = await edge.open_demo_for_agent(
        agent,
        call_type="default",
        call_id="mentor-session-001",
    )

    print("\n🎉 Join here:\n")
    print(demo_url)
    print("\n")

    # ---------------------------------------------------
    # JOIN CALL + START VOICE PIPELINE
    # ---------------------------------------------------
    print("🎧 Waiting for participants...")

    async with agent.join(call):
        print("✅ Agent connected")

        # ⭐ CRITICAL FIX:
        # subscribe ONLY to audio (prevents Stream timeout bug)
        agent.setup_event_handling(subscribe_video=False)

        print("🎧 Waiting for participant...")
        await agent.wait_for_participant()

        print("👤 Participant joined!")
        print("🎙️ Mentor is listening... Speak now!")

        print("\n📡 Processing pipeline:")
        print("   audio → Deepgram STT")
        print("   text  → Gemini LLM")
        print("   reply → ElevenLabs TTS\n")

        # Keep agent alive
        while not agent.closed:
            await asyncio.sleep(0.1)


# ---------------------------------------------------
# RUN PROGRAM
# ---------------------------------------------------
if __name__ == "__main__":
    asyncio.run(main())