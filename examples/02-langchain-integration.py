"""
StudioMeyer Memory + LangChain Integration Example

Shows how to use StudioMeyer Memory as persistent memory for LangChain agents.
The agent stores learnings and retrieves context from memory before responding.

Requirements:
  pip install langchain langchain-anthropic requests

Docs: https://memory.studiomeyer.io
"""

import os
import requests
from langchain.tools import tool
from langchain_anthropic import ChatAnthropic

API_URL = os.getenv("NEX_API_URL", "https://memory.studiomeyer.io")
API_KEY = os.getenv("NEX_API_KEY", "nex_your_key_here")  # Set via: export NEX_API_KEY=nex_...

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}


@tool
def remember(content: str, category: str = "insight") -> str:
    """Store a learning in persistent memory. Use this when you learn something worth remembering."""
    resp = requests.post(f"{API_URL}/api/learn", headers=headers, json={
        "category": category,
        "content": content,
        "source": "automated",
    })
    data = resp.json()
    return f"Stored: {data.get('action', 'unknown')} \u2014 {data.get('message', '')}"


@tool
def recall(query: str) -> str:
    """Search persistent memory for relevant information. Use this before answering questions."""
    resp = requests.post(f"{API_URL}/api/search", headers=headers, json={
        "query": query,
        "limit": 5,
        "recencyWeight": 0.3,
    })
    data = resp.json()
    results = data.get("results", [])
    if not results:
        return "No relevant memories found."

    memories = []
    for r in results:
        memories.append(f"[{r.get('type', 'unknown')}] {r.get('content', '')[:200]}")
    return "\n".join(memories)


@tool
def track_entity(name: str, entity_type: str, facts: list[str]) -> str:
    """Track a person, tool, or concept in the Knowledge Graph."""
    resp = requests.post(f"{API_URL}/api/entity", headers=headers, json={
        "name": name,
        "entityType": entity_type,
        "observations": facts,
    })
    data = resp.json()
    return f"Entity '{name}' updated with {data.get('observationsAdded', 0)} observations"


if __name__ == "__main__":
    llm = ChatAnthropic(model="claude-sonnet-4-5-20241022")
    tools = [remember, recall, track_entity]

    print("LangChain agent with StudioMeyer Memory is ready!")
    print("Tools available:", [t.name for t in tools])
    print()
    print("Example usage:")
    print('  recall("deployment process")')
    print('  remember("Always run migrations before deploying")')
    print('  track_entity("PostgreSQL", "tool", ["Primary database", "Version 16"])')
