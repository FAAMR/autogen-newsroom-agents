# capstone_newsroom_autogen.py
import asyncio
from agents_autogen import make_reporter_agent, make_writer_agent, make_critic_agent
from tools_autogen import fetch_simulated_news
from orchestrators_autogen import SequentialPipelineAutoGen

def build_tool_map():
    # Defines the tools available to the agents
    return {"fetch_simulated_news": fetch_simulated_news}

async def main(topic: str = "AI Stock Trends"):
    print(f"Starting Newsroom for topic: {topic}...")
    
    # assemble agents
    # FIX: We now pass 'tool_map' to the reporter so it can fetch news
    reporter = make_reporter_agent(name="ReporterAgent", tool_map=build_tool_map())
    writer = make_writer_agent(name="WriterAgent")
    critic = make_critic_agent(name="CriticAgent")

    # FIX: Set max_rounds=2 to prevent long wait times
    pipeline = SequentialPipelineAutoGen(reporter=reporter, writer=writer, critic=critic, max_rounds=2)
    
    result = await pipeline.run(topic)
    
    # print run log
    print("\n=== CAPSTONE NEWSROOM (AutoGen) RUN LOG ===")
    print("Topic:", topic)
    print("\n--- Raw Text Artifact ---")
    print(result["raw_text"])
    print("\n--- Editorial Output ---")
    print("final_intro:", result["final_intro"])
    print("rounds:", result["rounds"])
    print("status:", result["status"])
    return result

if __name__ == "__main__":
    import sys
    topic = "AI Stock Trends" if len(sys.argv) < 2 else " ".join(sys.argv[1:])
    asyncio.run(main(topic))