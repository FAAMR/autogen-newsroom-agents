import asyncio
import random
from typing import List, Dict

async def fetch_simulated_news(topic: str, n: int = 2) -> List[Dict]:
    """
    Simulated async tool for AgentChat. Returns n fake articles about 'topic'.
    """
    await asyncio.sleep(0.05)
    sample_leads = [
        f"{topic} continues to attract investor interest after recent breakthroughs",
        f"New study shows dramatic shifts in {topic} adoption across industries",
        f"Startups focused on {topic} raise fresh capital in a busy funding round",
        f"Regulators weigh new rules that could reshape how {topic} is used"
    ]
    sample_bodies = [
        "Analysts say momentum is driven by enterprise adoption and consumer demand.",
        "A series of product launches and partnerships has accelerated development.",
        "Market observers expect the next twelve months to be crucial for startups."
    ]
    results = []
    for i in range(n):
        results.append({
            "id": f"{topic.lower().replace(' ','_')}_art_{i+1}",
            "headline": random.choice(sample_leads),
            "body": random.choice(sample_bodies) + f" (simulated article #{i+1})"
        })
    return results
