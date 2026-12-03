# AutoGen Multi-Agent Newsroom Capstone

An asynchronous multi-agent newsroom pipeline built with `autogen-agentchat` and Groq (`llama-3.1-8b-instant`). A reporter tool fetches simulated news articles for a given topic, and a writer/critic editorial team iterates in rounds until the critic approves the newsletter intro or reaches `max_rounds`.

## Project Structure

- `capstone_newsroom_Autogen1.py` — Entry point (`main(topic)`) that assembles the agents, runs `SequentialPipelineAutoGen`, and prints the raw articles and editorial result.
- `agents_autogen.py` — Initializes the Groq `OpenAIChatCompletionClient` (`llama-3.1-8b-instant`) and factory functions (`make_reporter_agent`, `make_writer_agent`, `make_critic_agent`, `make_user_proxy`).
- `orchestrators_autogen.py` — Defines `SequentialPipelineAutoGen`, coordinating article retrieval and a `RoundRobinGroupChat` loop between `WriterAgent` and `CriticAgent` with `MaxMessageTermination(max_messages=2)` per round and API cooldown handling.
- `tools_autogen.py` — Provides the async `fetch_simulated_news(topic, n=2)` tool returning simulated news articles.
- `requirements.txt` — Python dependencies (`autogen-agentchat>=0.7.5`, `asyncio`).

## Setup & Usage

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   pip install autogen-ext[openai]
   ```
2. Set your Groq API key:
   ```bash
   export GROQ_API_KEY="your_groq_api_key"
   ```
   *(On Windows PowerShell: `$env:GROQ_API_KEY="your_groq_api_key"`)*
3. Run the pipeline (defaults to `"AI Stock Trends"` if no topic argument is passed):
   ```bash
   python capstone_newsroom_Autogen1.py "AI Stock Trends"
   ```
