# AI Engineering Agents Memory

A practical Python reference for long-term per-user memory and short-term
LangGraph checkpointing. Both examples use Groq for LLM inference.

## Technology

- Python 3.12
- LangChain 1.4.7 / LangChain Core 1.7.0
- LangChain Groq 1.1.0
- LangGraph 1.x and LangGraph AgentCore AWS checkpoint
- Strands Agents 1.x
- Mem0 memory tools
- FastEmbed and local FAISS
- DuckDuckGo `ddgs`
- pytest, Ruff, Mypy, and uv

## Repository Structure

```text
src/
  config/  core/  providers/  embeddings/  tools/
  long_term_memory/  short_term_memory/  utils/
examples/01_personalized_memory/
examples/02_agent_checkpointing/
tests/unit/ tests/integration/
docs/ notebooks/
```

## Architecture

```mermaid
flowchart LR
  U[User] --> E[Example]
  E --> A[Agent Service]
  A --> G[Groq]
  A -->|Mem0| M[User-bound memory]
  M --> F[FastEmbed + local FAISS]
  A -->|Checkpoint| L[LangGraph]
  L --> AC[AgentCore Memory]
```

## Installation

```bash
uv sync --all-groups
cp .env.example .env
```

Set `GROQ_API_KEY`. Configure AWS credentials for Example 2.

```dotenv
GROQ_API_KEY=
GROQ_MODEL_ID=openai/gpt-oss-120b
GROQ_BASE_URL=https://api.groq.com/openai/v1
MEM0_LLM_MODEL=llama-3.3-70b-versatile
AWS_REGION=us-east-1
MEM0_DIR=.mem0_course
```

`GROQ_MODEL_ID` runs the Strands agent; `MEM0_LLM_MODEL` runs Mem0's
JSON-based memory extraction and should name a Groq model that supports JSON
mode.

## Examples

Example 1 binds memory to each normalized user ID and uses sequential Strands
tool execution to avoid concurrent local FAISS writes:

```bash
uv run python examples/01_personalized_memory/main.py
```

Example 2 creates or retrieves an AgentCore resource and uses Groq with
`AgentCoreMemorySaver`:

```bash
uv run python examples/02_agent_checkpointing/main.py
```

The second example does not delete memory automatically. Delete it explicitly
through `AgentCoreCheckpointService.delete_memory(memory_id)`.

## Testing

```bash
uv run pytest tests/unit
uv run pytest tests/unit --cov=config --cov=core --cov=embeddings --cov=long_term_memory --cov=providers --cov=short_term_memory --cov=tools --cov=utils
uv run pytest tests/integration -m integration
uv run ruff check .
uv run mypy src
```

Unit tests mock external services and require no API keys or AWS credentials.
Integration tests require credentials and are never required by CI.

## AWS Prerequisites

Configure AWS credentials for a principal with these AgentCore permissions:

- `bedrock-agentcore:CreateMemory`
- `bedrock-agentcore:GetMemory`
- `bedrock-agentcore:ListMemories`
- `bedrock-agentcore:DeleteMemory`
- `bedrock-agentcore:CreateEvent`
- `bedrock-agentcore:ListEvents`
- `bedrock-agentcore:GetEvent`
- `bedrock-agentcore:DeleteEvent`

## Dependency Source

- LangChain 1.4.7, LangChain Core 1.7.0, LangChain Groq 1.1.0
- Strands Agents range `>=1.60.0,<2`
- Strands Agents Tools `>=0.8.9,<0.9`
- FastEmbed `>=0.5.0`
- DuckDuckGo `ddgs>=9.0`
- LangGraph `>=1.2,<2`
- LangGraph Checkpoint AWS `>=1.2,<2`
- Bedrock AgentCore `>=1.24,<2`

The generated lock currently resolves: LangChain 1.4.7, LangChain Core 1.7.0,
LangChain Groq 1.1.0, LangGraph 1.2.25, LangGraph Checkpoint AWS 1.3.2,
Bedrock AgentCore 1.30.0, Strands Agents 1.70.0,
Strands Agents Tools 0.8.12, Mem0 0.1.116, FastEmbed 0.10.0,
DuckDuckGo `ddgs` 9.16.1, Groq SDK 0.37.1, and boto3 1.45.6.

## Security and Limitations

- Groq is the only LLM provider.
- User IDs are normalized and bound in application code.
- Never place real personal data in public demos.
- Local FAISS is not a distributed or highly durable storage solution.
- AgentCore checkpointing requires AWS configuration.
- Mem0 is not a replacement for authorized data governance.

See [architecture](docs/architecture.md),
[long-term memory](docs/long-term-memory.md),
[short-term memory](docs/short-term-memory.md), and
[memory comparison](docs/memory-vs-checkpointing.md).
