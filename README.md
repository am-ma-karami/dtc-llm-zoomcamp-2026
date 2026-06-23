# LLM Zoomcamp - Homework 1: Agentic RAG

My solution for Module 1 homework of the [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp/) course by DataTalksClub.

## Results

| Question | Answer |
|----------|--------|
| Q1 - How many lesson pages? | **72** |
| Q2 - First search result filename | `01-agentic-rag/lessons/14-agentic-loop.md` |
| Q3 - Input tokens (full docs) | **7,112** |
| Q4 - Number of chunks | **295** |
| Q5 - Token reduction with chunking | **3x fewer** (2,295 vs 7,112) |
| Q6 - Agent search tool calls | **4** |

## What I built

1. **Data ingestion** - Fetched 72 lesson pages from the course repo using `gitsource` (commit `8c1834d`)
2. **Indexing** - Built a TF-IDF search index with `minsearch`
3. **RAG pipeline** - Retrieved top-5 results and prompted `gpt-5.4-mini` to answer
4. **Chunking** - Split long docs into 295 overlapping chunks (size=2000, step=1000), reducing input tokens by ~3x
5. **Agentic search** - Built an agent with OpenAI function calling that autonomously searches multiple times before answering

## Setup

```bash
uv sync
uv run python solve.py
```

## Submit

Homework submission: https://courses.datatalks.club/llm-zoomcamp-2026/homework/hw1
