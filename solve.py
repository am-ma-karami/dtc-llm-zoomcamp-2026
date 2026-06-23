import json
import os
from gitsource import GithubRepositoryDataReader, chunk_documents
from minsearch import Index
from openai import OpenAI

reader = GithubRepositoryDataReader(
    repo_owner="DataTalksClub",
    repo_name="llm-zoomcamp",
    commit_id="8c1834d",
    allowed_extensions={"md"},
    filename_filter=lambda path: "/lessons/" in path,
)

files = reader.read()

documents = []
for file in files:
    doc = file.parse()
    documents.append(doc)

print(f"Q1: Number of lesson pages: {len(documents)}")

index = Index(text_fields=["content"], keyword_fields=["filename"])
index.fit(documents)

query = "How does the agentic loop keep calling the model until it stops?"
results = index.search(query, num_results=5)

print(f"\nQ2: First result filename: {results[0]['filename']}")
print(f"Top 5 results:")
for i, r in enumerate(results):
    print(f"  {i+1}. {r['filename']}")

# Q3: RAG
client = OpenAI()

def rag_search(query, num_results=5):
    results = index.search(query, num_results=num_results)
    context_parts = []
    for r in results:
        context_parts.append(f"filename: {r['filename']}\n\n{r['content']}")
    context = "\n\n---\n\n".join(context_parts)
    return context

def llm(prompt):
    response = client.chat.completions.create(
        model="gpt-5.4-mini",
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content, response.usage

prompt_template = """
You're a course teaching assistant. Answer the QUESTION based on the CONTEXT below.
If the CONTEXT doesn't contain the answer, say "I don't know".

CONTEXT:
{context}

QUESTION:
{question}

Answer:
"""

context = rag_search(query)
prompt = prompt_template.format(context=context, question=query)
answer, usage = llm(prompt)

print(f"\nQ3: RAG answer: {answer[:200]}...")
print(f"Q3: Input tokens: {usage.prompt_tokens}")

# Q4: Chunking
chunks = chunk_documents(documents, size=2000, step=1000)
print(f"\nQ4: Number of chunks: {len(chunks)}")

# Q5: RAG with chunking
chunk_index = Index(text_fields=["content"], keyword_fields=["filename"])
chunk_index.fit(chunks)

def rag_search_chunks(query, num_results=5):
    results = chunk_index.search(query, num_results=num_results)
    context_parts = []
    for r in results:
        context_parts.append(f"filename: {r['filename']}\n\n{r['content']}")
    context = "\n\n---\n\n".join(context_parts)
    return context

context_chunks = rag_search_chunks(query)
prompt_chunks = prompt_template.format(context=context_chunks, question=query)
answer_chunks, usage_chunks = llm(prompt_chunks)

print(f"\nQ5: Chunked RAG answer: {answer_chunks[:200]}...")
print(f"Q5: Input tokens (chunked): {usage_chunks.prompt_tokens}")
print(f"Q5: Token reduction: {usage.prompt_tokens / usage_chunks.prompt_tokens:.1f}x fewer")

# Q6: Agent with search tool
search_tool_schema = {
    "type": "function",
    "function": {
        "name": "search",
        "description": "Search the course knowledge base for relevant lesson content. Use this to find information about course topics, concepts, and lessons.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The search query to find relevant course content."
                }
            },
            "required": ["query"]
        }
    }
}

def search(query: str) -> str:
    """Search the course knowledge base for relevant lesson content."""
    results = chunk_index.search(query, num_results=3)
    context_parts = []
    for r in results:
        context_parts.append(f"Source: {r['filename']}\n{r['content']}")
    return "\n\n---\n\n".join(context_parts)

messages = [
    {"role": "system", "content": "You're a course teaching assistant. Answer the student's question using the search tool. Make multiple searches with different keywords before answering."},
    {"role": "user", "content": "How does the agentic loop work, and how is it different from plain RAG?"},
]

tools = [search_tool_schema]
tool_call_count = 0

while True:
    response = client.chat.completions.create(
        model="gpt-5.4-mini",
        messages=messages,
        tools=tools,
    )

    message = response.choices[0].message

    if message.tool_calls:
        messages.append(message.model_dump())
        for tool_call in message.tool_calls:
            tool_call_count += 1
            fn_name = tool_call.function.name
            fn_args = json.loads(tool_call.function.arguments)
            print(f"  Tool call #{tool_call_count}: {fn_name}({fn_args})")

            result = search(fn_args["query"])

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": result,
            })
    else:
        print(f"\nQ6: Agent answer: {message.content}")
        print(f"Q6: Search tool calls: {tool_call_count}")
        break
