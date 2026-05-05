# Apex (思鉴) — Cognitive Architecture MCP Server

> **Think slow before acting fast. Structured analysis, actionable plans, adversarial verification, and continuous learning.**
> Transforms AI from System 1 (fast, intuitive) to System 2 (slow, deliberate) thinking.

## Overview

Apex is a cognitive architecture that imposes structured thinking before execution. Instead of jumping directly into implementation, Apex guides the AI through four phases:

1. **Think** — Decompose the problem, surface hidden assumptions, explore alternative solutions, assess risks, define success criteria
2. **Plan** — Lock a specification with Definition of Done checklists and immutability constraints
3. **Verify** — Adversarial self-review that finds critical flaws before they become bugs
4. **Learn** — Extract cognitive rules from experience for future use

Apex shares data storage with Synapse, enabling decisions made during analysis to persist across sessions.

## Quick Start

### Install

```bash
pip install mcp
```

### Run

```bash
python3 server.py
```

### MCP Client Configuration

```json
{
  "mcpServers": {
    "apex": {
      "command": "python3",
      "args": ["/path/to/apex/server.py"]
    }
  }
}
```

## Tools

### `apex_think`

Structured pre-analysis for complex problems. Breaks a question down into 5 analytical dimensions.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `question` | `string` | Yes | The problem or task to analyze |

**Analysis Dimensions:**

| # | Dimension | Purpose |
|---|-----------|---------|
| 1 | Problem Decomposition | Break into 2-5 independent sub-problems (MECE) |
| 2 | Implicit Assumptions | List unchecked assumptions, mark confirmed vs unverified |
| 3 | Solution Tree | At least 2 viable approaches (conservative, aggressive, compromise) |
| 4 | Risk Assessment | Probability and impact assessment for each risk |
| 5 | Success Criteria | Verifiable, quantifiable completion definitions |

**Returns:** Structured framework (auto-saved to Synapse for cross-session persistence).

### `apex_plan`

Convert analysis into a locked, actionable specification.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `spec` | `string` | Yes | Specification, typically apex_think output + chosen solution |

**Includes:**
- Ordered execution steps with verification gates
- Definition of Done checklist
- Immutability constraints (spec cannot change during execution)

### `apex_verify`

Adversarial self-verification. Reviews an implementation against its specification from an adversary's perspective.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `task_spec` | `string` | Yes | Task specification |
| `implementation` | `string` | Yes | Implementation description (code, config, docs) |

**Review Levels:**

| Level | Meaning | Required Action |
|-------|---------|-----------------|
| Red | Critical flaw: functional error, security vulnerability | Must fix before continuing |
| Yellow | Suspicious: code smell, edge case, performance issue | Explain or fix |
| Green | Passed: correct and compliant | Explicit acknowledgment |

### `apex_learn`

Extract a cognitive rule from experience. Stored in both the Apex rules directory and Synapse for cross-session availability.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `experience` | `string` | Yes | What happened, what worked/didn't work |
| `context` | `string` | No | When this rule applies |
| `tags` | `array` | No | Search tags |

**Returns:** Structured rule with formatted output.

### `apex_rules`

Retrieve stored cognitive rules by keyword.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `query` | `string` | No | Keyword search in rule content and context |
| `limit` | `integer` | No | Max results (default 10) |

## Prompts

Apex also provides MCP prompt templates that guide AI behavior:

### `apex_think_prompt`

Injects a "System 2 slow thinking" template into the conversation, prompting the AI to complete structured analysis before executing. Useful as a pre-task prompt injection.

### `apex_verify_prompt`

Injects an adversary-mode review template, transforming the AI into a critical reviewer that finds flaws rather than building solutions. Useful as a pre-review prompt injection.

## Configuration

No external configuration required. Storage directories are created automatically.

### Storage

```
~/.neuroforge/synapse/records/     <- Shared with Synapse (apex_think, apex_plan outputs)
~/.neuroforge/apex/rules/          <- Apex-specific cognitive rules
```

## Workflow Example

```
Problem: "Migrate the authentication service from JWT to OAuth2"

Step 1: apex_think
  -> Decompose: token validation, user mapping, client registration, testing
  -> Assumptions: all users have email, existing JWT can coexist during migration
  -> Solutions: A) big-bang migration B) gradual dual-support C) hybrid
  -> Risks: token invalidation, client downtime
  -> Success: all existing users can authenticate, zero downtime

Step 2: apex_plan
  -> Specification: "Gradual migration over 1 week, dual token support"
  -> Steps: [1] Add OAuth2 validation, [2] Dual token support, [3] Migrate users, [4] Remove JWT
  -> DoD: all tests pass, no auth errors for 48h, rollback plan exists

Step 3: (build implementation using Forge or manually)

Step 4: apex_verify
  -> Red: OAuth2 refresh token not handled
  -> Yellow: fallback to JWT has no timeout
  -> Green: token validation, user mapping

Step 5: apex_learn
  -> Experience: "OAuth2 needs refresh token handling from day one"
  -> Context: "Any OAuth2 migration requires dual token strategy"
  -> Tags: ["oauth2", "auth", "migration"]
```

---

## Upgrade to Apex Pro

Apex Pro adds knowledge graph visualization, team learning, and advanced analytics.

| Feature | Open Source (Free) | Pro |
|---------|:-:|:-:|
| Structured analysis (Think) | Yes | Yes |
| Specification locking (Plan) | Yes | Yes |
| Adversarial verification (Verify) | Yes | Yes |
| Cognitive rules (Learn) | Yes | Yes |
| **Knowledge graph visualization** | — | Yes |
| **Cross-session pattern learning** | — | Yes |
| **Team knowledge sharing** | — | Yes |
| **Custom prompt templates** | — | Yes |
| **Advanced analytics dashboard** | — | Yes |
| **API-based integration** | — | Yes |
| **Priority support** | Community | 24h SLA |

**Ready for more?** [Explore Apex Pro](https://neuroforge.ai/pricing)

---

## Design Philosophy

### System 2 over System 1
Apex is explicitly designed to counter the "fast thinking" bias of large language models. By enforcing structured analysis before action, it reduces hallucinations, missed edge cases, and superficial solutions.

### Framework, Not Fill-In
Apex provides analytical frameworks (MECE decomposition, adversary review) that guide thinking. The AI fills in the content, but the structure forces completeness.

### Integrated Memory
Analysis outputs are automatically saved to Synapse, making them available in future sessions. Cognitive rules learned via `apex_learn` persist across sessions, compounding the AI's effectiveness over time.

### Immutable Specifications
Once a specification is locked via `apex_plan`, it cannot be modified during execution. This prevents scope creep and ensures the implementation stays focused. Changes require an explicit return to the planning phase.

### Adversarial Check
The verification phase uses an adversarial perspective — the AI actively looks for problems rather than confirming its own work. This catches blind spots that self-review typically misses.

## Relationship to Other Products

| Product | Relationship |
|---------|-------------|
| Synapse | Shared storage layer for analysis records |
| Forge | Forge executes the tasks that Apex plans |
| LifeLog | LifeLog records the learning process |
| Claude | Apex provides the cognitive framework; Claude provides the intelligence |

## Dependencies

- `mcp` (FastMCP) — MCP server framework
- Python standard library (`json`, `glob`, `datetime`)

## Data Location

```
~/.neuroforge/synapse/records/     (shared with Synapse)
~/.neuroforge/apex/rules/          (cognitive rules)
```

## Related Products

| Product | Description |
|---------|-------------|
| [Synapse](../synapse/README.md) | Shared memory layer for analysis records |
| [Forge](../forge/README.md) | Task execution engine for Apex-generated plans |
| [LifeLog](../lifelog/README.md) | Personal life logging |
