import os
from typing import Optional
from autogen_agentchat.agents import AssistantAgent, UserProxyAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient

# --- CONFIGURATION: GROQ (8B Model) ---
try:
    model_client = OpenAIChatCompletionClient(
        model="llama-3.1-8b-instant", 
        base_url="https://api.groq.com/openai/v1",
        api_key=os.environ.get("GROQ_API_KEY"),
        model_info={
            "vision": False,
            "function_calling": True,
            "json_output": True,
            "family": "llama"
        }
    )
    print("✓ Groq (8B-Instant) client initialized successfully")
except Exception as e:
    print(f"Failed to initialize Groq client: {e}")
    model_client = None

# --- AGENT FACTORIES ---

# We add **kwargs here to accept 'tool_map' or any other extra arguments
# without crashing.

def make_reporter_agent(name: str, **kwargs) -> AssistantAgent:
    if model_client is None:
        raise ValueError("Model client failed to initialize.")
    
    return AssistantAgent(
        name=name,
        description="Reporter - persona: fetch news using a simulated tool",
        model_client=model_client,
        system_message="You are a reporter. You fetch news articles and present them clearly.",
        # We pass the tools if they are in kwargs, otherwise empty
        tools=kwargs.get("tools", []) 
    )

def make_writer_agent(name: str, **kwargs) -> AssistantAgent:
    if model_client is None:
        raise ValueError("Model client failed to initialize.")
    
    return AssistantAgent(
        name=name,
        description="Writer - persona: produce a concise newsletter intro",
        model_client=model_client,
        system_message="You are a writer. Your goal is to write a short, engaging intro paragraph based on the news provided.",
    )

def make_critic_agent(name: str, **kwargs) -> AssistantAgent:
    if model_client is None:
        raise ValueError("Model client failed to initialize.")
    
    return AssistantAgent(
        name=name,
        description="Critic - persona: review drafts",
        model_client=model_client,
        system_message="You are a critic. You review the writer's draft. If it is good, reply with 'APPROVE'. If it needs work, reply with specific feedback.",
    )

def make_user_proxy(name: str, **kwargs) -> UserProxyAgent:
    return UserProxyAgent(
        name=name,
        description="UserProxy - human supervisor",
    )