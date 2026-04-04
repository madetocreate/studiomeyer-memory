/**
 * StudioMeyer Memory \u2014 Basic Usage Example (TypeScript)
 *
 * Shows how to store memories and search them using the REST API.
 * Uses only fetch (no SDK required).
 *
 * Docs: https://memory.studiomeyer.io
 */

const API_URL = process.env.NEX_API_URL ?? "https://memory.studiomeyer.io";
const API_KEY = process.env.NEX_API_KEY ?? "nex_your_key_here"; // Set via: export NEX_API_KEY=nex_...

const headers = {
  Authorization: `Bearer ${API_KEY}`,
  "Content-Type": "application/json",
};

async function learn(category: string, content: string, tags?: string[]) {
  const resp = await fetch(`${API_URL}/api/learn`, {
    method: "POST",
    headers,
    body: JSON.stringify({ category, content, tags }),
  });
  return resp.json();
}

async function search(query: string, options?: Record<string, unknown>) {
  const resp = await fetch(`${API_URL}/api/search`, {
    method: "POST",
    headers,
    body: JSON.stringify({ query, ...options }),
  });
  return resp.json();
}

async function createEntity(
  name: string,
  entityType: string,
  observations: string[]
) {
  const resp = await fetch(`${API_URL}/api/entity`, {
    method: "POST",
    headers,
    body: JSON.stringify({ name, entityType, observations }),
  });
  return resp.json();
}

async function decide(title: string, decision: string, reasoning: string) {
  const resp = await fetch(`${API_URL}/api/decide`, {
    method: "POST",
    headers,
    body: JSON.stringify({ title, decision, reasoning }),
  });
  return resp.json();
}

async function main() {
  console.log("Storing memories...");

  await learn(
    "architecture",
    "API gateway uses token bucket rate limiting at 5000 req/min",
    ["api", "performance"]
  );

  await learn(
    "pattern",
    "Always use connection pooling \u2014 max 20 connections per service",
    ["database"]
  );

  console.log("Creating entities...");

  await createEntity("Redis", "tool", [
    "In-memory key-value store",
    "Used for session caching",
    "Cluster mode with 3 nodes",
  ]);

  console.log("Logging decision...");

  await decide(
    "Redis for rate limiting",
    "Use Redis token bucket over PostgreSQL-based rate limiting",
    "Sub-millisecond latency required for rate limit checks"
  );

  console.log("\nSearching for 'rate limiting'...");
  const results = await search("rate limiting", { limit: 5 });

  for (const r of results.results || []) {
    console.log(`  [${r.type}] ${(r.content || "").slice(0, 80)}...`);
  }

  console.log("\nDone!");
}

main().catch(console.error);
