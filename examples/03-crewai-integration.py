"""
StudioMeyer Memory + CrewAI Integration Example

Shows how to give CrewAI agents persistent, shared memory.
Agents store and retrieve knowledge across sessions.

Requirements:
  pip install crewai requests

Docs: https://memory.studiomeyer.io
"""

import os
import requests

API_URL = os.getenv("NEX_API_URL", "https://memory.studiomeyer.io")
API_KEY = os.getenv("NEX_API_KEY", "nex_your_key_here")  # Set via: export NEX_API_KEY=nex_...

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}


class NexMemory:
    """Shared memory backend for CrewAI agents using StudioMeyer Memory."""

    def __init__(self, agent_id: str = None):
        self.agent_id = agent_id

    def store(self, content: str, category: str = "insight") -> dict:
        """Store a learning, optionally scoped to an agent."""
        data = {"category": category, "content": content, "source": "automated"}
        if self.agent_id:
            data["agentId"] = self.agent_id
        resp = requests.post(f"{API_URL}/api/learn", headers=headers, json=data)
        return resp.json()

    def search(self, query: str, limit: int = 5, cross_agent: bool = True) -> list:
        """Search memories. Cross-agent by default (all agents' memories)."""
        data = {"query": query, "limit": limit}
        if not cross_agent and self.agent_id:
            data["agentId"] = self.agent_id
        resp = requests.post(f"{API_URL}/api/search", headers=headers, json=data)
        return resp.json().get("results", [])

    def decide(self, title: str, decision: str, reasoning: str) -> dict:
        """Log a decision with reasoning for traceability."""
        data = {"title": title, "decision": decision, "reasoning": reasoning}
        if self.agent_id:
            data["agentId"] = self.agent_id
        resp = requests.post(f"{API_URL}/api/decide", headers=headers, json=data)
        return resp.json()

    def track(self, name: str, entity_type: str, facts: list[str]) -> dict:
        """Track an entity in the Knowledge Graph."""
        resp = requests.post(f"{API_URL}/api/entity", headers=headers, json={
            "name": name, "entityType": entity_type, "observations": facts,
        })
        return resp.json()


if __name__ == "__main__":
    research_memory = NexMemory(agent_id="research-agent")
    coder_memory = NexMemory(agent_id="code-agent")
    reviewer_memory = NexMemory(agent_id="review-agent")

    research_memory.store(
        content="OpenAI deprecated completions API, migration to chat/completions by June 2026",
        category="research",
    )

    coder_memory.store(
        content="Use retry with exponential backoff for all external API calls",
        category="pattern",
    )

    reviewer_memory.store(
        content="Missing error handling in API integration code",
        category="mistake",
    )

    print("Cross-agent search for 'API integration':")
    results = research_memory.search("API integration", cross_agent=True)
    for r in results:
        print(f"  [{r.get('type')}] {r.get('content', '')[:80]}...")

    print("\nResearch agent's own memories about 'OpenAI':")
    results = research_memory.search("OpenAI", cross_agent=False)
    for r in results:
        print(f"  [{r.get('type')}] {r.get('content', '')[:80]}...")

    print("\nShared memory is ready for your CrewAI agents!")
