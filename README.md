# LLM Zoomcamp - Homework Solutions

Solutions for the [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp/) course by DataTalksClub.

## Homework 3: AI Orchestration with Kestra

### Results

| Question | Answer | Verified |
|----------|--------|----------|
| Q1 - Why AI Copilot generates better flows | AI Copilot has access to current Kestra plugin documentation | Conceptual |
| Q2 - Non-RAG response description | Vague, generic, or fabricated — the model guesses from training data | Conceptual |
| Q3 - Output tokens (short summary) | 60-100 tokens | 67 tokens ✓ |
| Q4 - Long vs short summary ratio | 2-5x more | 2.4x more ✓ |
| Q5 - 3 sentences vs 1 sentence ratio | 2-4x more | 1.82x (~2x) ✓ |
| Q6 - Best practices for compliance | Use traditional task-based workflows for predictability and auditability | Conceptual |

### Key Learnings

1. **Context Engineering**: Generic AI assistants hallucinate because they lack current documentation. Kestra's AI Copilot is grounded in actual plugin docs.

2. **RAG**: Without retrieval context, LLMs guess from training data. RAG grounds responses in real documentation for accuracy.

3. **Token Usage**: Summary length directly impacts token consumption. Short summaries (1-2 sentences) use ~60-100 tokens, while long summaries (1-3 paragraphs) use 2-5x more.

4. **Best Practices**: For deterministic, auditable workflows in regulated industries, traditional task-based workflows are preferred over AI agents.

### Verification

Run the verification script to reproduce the token usage results:

```bash
uv run python verify_hw3.py
```

## Homework 1: Agentic RAG

### Results

| Question | Answer |
|----------|--------|
| Q1 - How many lesson pages? | 72 |
| Q2 - First search result filename | `01-agentic-rag/lessons/14-agentic-loop.md` |
| Q3 - Input tokens (full docs) | 7,112 |
| Q4 - Number of chunks | 295 |
| Q5 - Token reduction with chunking | 3x fewer (2,295 vs 7,112) |
| Q6 - Agent search tool calls | 4 |

### What I built

1. **Data ingestion** - Fetched 72 lesson pages from the course repo using `gitsource`
2. **Indexing** - Built a TF-IDF search index with `minsearch`
3. **RAG pipeline** - Retrieved top-5 results and prompted `gpt-5.4-mini` to answer
4. **Chunking** - Split long docs into 295 overlapping chunks, reducing input tokens by ~3x
5. **Agentic search** - Built an agent with OpenAI function calling that autonomously searches multiple times

### Setup

```bash
uv sync
uv run python solve.py
```

## Links

- Course: [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp/)
- HW1 Submission: https://courses.datatalks.club/llm-zoomcamp-2026/homework/hw1
- HW3 Submission: https://courses.datatalks.club/llm-zoomcamp-2026/homework/hw3
