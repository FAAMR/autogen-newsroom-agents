import asyncio
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.conditions import MaxMessageTermination  # <--- NEW IMPORT
from typing import Dict, Any
from tools_autogen import fetch_simulated_news

class SequentialPipelineAutoGen:
    def __init__(self, reporter: AssistantAgent, writer: AssistantAgent, critic: AssistantAgent, max_rounds: int = 5):
        self.reporter = reporter
        self.writer = writer
        self.critic = critic
        self.max_rounds = max_rounds

    async def run(self, topic: str) -> Dict[str, Any]:
        # Step 1: Fetch articles
        articles = await fetch_simulated_news(topic)
        raw_text = "\n\n".join([f"HEADLINE: {a['headline']}\n{a['body']}" for a in articles])

        # Step 2: Editorial loop
        combined_raw = raw_text
        rounds = 0
        final_intro = None
        status = "MAX_ROUNDS_REACHED"

        while rounds < self.max_rounds:
            rounds += 1
            print(f"--- Round {rounds} ---")

            # 1. Truncate text to avoid token limits (keep ~1500 chars)
            truncated_input = combined_raw[-1500:] if len(combined_raw) > 1500 else combined_raw
            
            # 2. FIX: Define termination in the constructor
            # Stop after 2 messages (1 from Writer + 1 from Critic) to prevent infinite loops
            termination = MaxMessageTermination(max_messages=2)

            # 3. FIX: Create team with the termination condition
            team_editorial = RoundRobinGroupChat(
                participants=[self.writer, self.critic], 
                name=f"EditorialTeam_Round_{rounds}",
                termination_condition=termination
            )
            
            # 4. FIX: Add delay for Groq rate limits
            if rounds > 1:
                print("Waiting 10s for API cooldown...")
                await asyncio.sleep(10)

            # 5. FIX: Run without invalid arguments
            team_result = await team_editorial.run(task=truncated_input)
            
            # Extract messages
            all_msgs_objects = team_result.messages
            writer_msgs = [m.content for m in all_msgs_objects if getattr(m, "source", "") == self.writer.name]
            critic_msgs = [m.content for m in all_msgs_objects if getattr(m, "source", "") == self.critic.name]

            # Get latest content
            writer_response = writer_msgs[-1] if writer_msgs else truncated_input
            critic_response = critic_msgs[-1] if critic_msgs else "REQUEST_CHANGES"

            final_intro = writer_response

            # Check for approval
            if "APPROVE" in critic_response.strip().upper():
                status = "APPROVED"
                break
            else:
                # Prepare input for next round
                combined_raw = f"{writer_response}\n\n[FEEDBACK]: {critic_response[:500]}"

        return {"raw_text": raw_text, "final_intro": final_intro, "rounds": rounds, "status": status}