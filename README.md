# StudioMeyer Memory

AI Memory Server for Claude Code and AI Agents.

> **52 MCP tools** · Knowledge Graph · Semantic Search · Multi-Agent · Session Tracking · Self-Improvement

[![MCP Registry](https://img.shields.io/badge/MCP_Registry-io.studiomeyer%2Fmemory-blue)](https://registry.modelcontextprotocol.io)
[![MCPize](https://img.shields.io/badge/MCPize-studiomeyer--memory-purple)](https://mcpize.com/mcp/studiomeyer-memory)

## What is StudioMeyer Memory?

StudioMeyer Memory gives AI agents **persistent memory across sessions**. Instead of starting fresh every conversation, your agent remembers what it learned, what decisions were made, and what patterns emerged.

### Features

- **52 MCP Tools** — Learning, search, entities, sessions, skills, decisions, maintenance
- **Knowledge Graph** — Entities, observations, typed relations (free tier!)
- **Semantic Search** — pgvector embeddings with HNSW index
- **Full-Text Search** — Trigram matching for fuzzy queries
- **Session Tracking** — Automatic context loading from previous sessions
- **Multi-Agent Support** — Agent namespaces with cross-agent search
- **Skill Tracking** — Track what tools/patterns work for what tasks
- **Self-Improvement** — Evolve, reflect, synthesize across sessions
- **Import** — Bring your ChatGPT, Claude, Gemini, Copilot, Perplexity history
- **Admission Control** — 5-factor gatekeeper prevents duplicate/low-quality memories
- **Adaptive Decay** — Important memories fade 6x slower (FadeMem algorithm)

### Why StudioMeyer Memory?

| Feature | StudioMeyer Memory | Mem0 | Zep | Letta |
|---------|-------------------|------|-----|-------|
| MCP Tools | 52 | ~10 | ~15 | ~8 |
| Knowledge Graph | ✅ Free tier | $249/mo | ✅ (Neo4j) | ❌ |
| Semantic Search | ✅ | ✅ | ✅ | ✅ |
| Multi-Agent | ✅ | ✅ | ❌ | ❌ |
| Import History | ✅ 5 platforms | ❌ | ❌ | ❌ |
| Self-Improvement | ✅ | ❌ | ❌ | ❌ |
| MCP Native | ✅ | ❌ (SDK) | ❌ (SDK) | ❌ (SDK) |
| EU Hosted | ✅ (Supabase EU) | ❌ (US) | ❌ | ❌ |
| Pricing | $29/mo | $99-249/mo | $20/mo | $20-100/mo |

## Quick Start

### Claude Code

```bash
claude mcp add --transport http studiomeyer-memory https://memory.studiomeyer.io/mcp
```

### Claude Desktop / Cursor / VS Code

```json
{
  "mcpServers": {
    "studiomeyer-memory": {
      "url": "https://memory.studiomeyer.io/mcp"
    }
  }
}
```

### ChatGPT / OpenAI

Settings → Connectors → Add Custom Connector:
- **URL:** `https://memory.studiomeyer.io/mcp`
- **Auth:** OAuth 2.1 (automatic)

### Via MCPize

```bash
npx mcpize install studiomeyer-memory
```

## First Steps

Once connected, your AI agent has access to 52 memory tools. Start with:

```
Call nex_session_start() to begin a session.
Call nex_guide("quickstart") to learn how everything works.
```

### Essential Tools

| Tool | What it does |
|------|-------------|
| `nex_session_start` | Start a session, load previous context |
| `nex_learn` | Store a learning with duplicate prevention |
| `nex_search` | Search memories (semantic + full-text) |
| `nex_entity_create` | Create a knowledge graph entity |
| `nex_entity_search` | Find entities by name or type |
| `nex_decide` | Log a decision with reasoning |
| `nex_skill` | Track what tools/patterns work |
| `nex_guide` | Get help on any topic |
| `nex_import` | Import AI history (ChatGPT, Claude, etc.) |
| `nex_reflect` | Run self-reflection cycle |

## Pricing

| | Free | Pro | Team |
|---|---|---|---|
| **Price** | $0 | $29/mo | $49/mo |
| **Calls/day** | 200 | 2,000 | Unlimited |
| **Learnings** | 1,200 | 30,000 | Unlimited |
| **Entities** | 120 | 1,200 | Unlimited |
| **Knowledge Graph** | ✅ | ✅ | ✅ |
| **All 52 Tools** | ✅ | ✅ | ✅ |
| **Semantic Search** | ✅ | ✅ | ✅ |
| **Reranking** | — | ✅ | ✅ |
| **Multi-Agent** | — | ✅ | ✅ |
| **API Keys** | 1 | 3 | 20 |
| **Import** | 1x | Unlimited | Unlimited |

All plans include all 52 tools. Knowledge Graph included from Free tier.

## Authentication

StudioMeyer Memory uses **OAuth 2.1** with PKCE (RFC 9728). When you connect via Claude Code or Claude Desktop, the OAuth flow starts automatically — no API key needed.

For programmatic access, register a client via Dynamic Client Registration (RFC 7591).

## Links

- **Website:** [memory.studiomeyer.io](https://memory.studiomeyer.io)
- **MCPize:** [mcpize.com/mcp/studiomeyer-memory](https://mcpize.com/mcp/studiomeyer-memory)
- **MCP Registry:** `io.studiomeyer/memory`
- **Status:** [memory.studiomeyer.io/health](https://memory.studiomeyer.io/health)
- **Company:** [studiomeyer.io](https://studiomeyer.io)

## Support

Once connected, call `nex_guide(topic)` for help. Available topics:
`quickstart`, `beginner`, `session`, `search`, `entities`, `learn`, `import`, `analytics`, `maintenance`, `tips`, `limitations`, `comparison`

## License

StudioMeyer Memory is a hosted SaaS product. This repository contains documentation only.

---

Built by [StudioMeyer](https://studiomeyer.io) — AI Agency from Spain.
