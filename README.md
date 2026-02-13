# ⚡ RAG Tutorial 14 — Real-Time RAG with Streaming

<p align="center">
  <a href="https://github.com/kishore2797/mastering-rag"><img src="https://img.shields.io/badge/Series-Mastering_RAG-blue?style=for-the-badge" /></a>
  <img src="https://img.shields.io/badge/Part-14_of_16-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Difficulty-Advanced-orange?style=for-the-badge" />
</p>

> **Part of the [Mastering RAG](https://github.com/kishore2797/mastering-rag) tutorial series**  
> Previous: [13 — RAG Evaluation](https://github.com/kishore2797/rag-13-evaluation-framework) | Next: [15 — Cost Optimization](https://github.com/kishore2797/rag-15-cost-optimization)

---

## 🌍 Real-World Scenario

> A news organization uses RAG to help journalists find background info from their article archive. New articles are published every hour. **With batch re-indexing**, the latest breaking news won't appear in search for hours. **With incremental indexing**, new articles are searchable within seconds of publication. And when a journalist asks a complex question, the answer **streams in token-by-token** — just like ChatGPT — instead of making them wait 8 seconds staring at a spinner.

---

## 🏗️ What You'll Build

A RAG system with **live document ingestion** (add/update/delete without re-indexing everything), **change detection**, **incremental index updates**, and **streaming answers** via Server-Sent Events (SSE).

```
Live Ingestion:
  POST doc (id=1) ──→ Background: chunk → embed → index
  PUT  doc (id=1) ──→ Detect change → Update only affected chunks
  DEL  doc (id=1) ──→ Remove from index (no full re-index)

Streaming Query:
  "What is...?" ──→ Retrieve ──→ SSE stream: [sources] → [token] → [token] → [done]
```

## 🔑 Key Concepts

- **Incremental indexing**: add/update/delete documents without rebuilding the entire index
- **Change detection**: identify new, modified, and deleted documents
- **SSE streaming**: send answer tokens to the frontend as they're generated
- **Background processing**: ingestion runs asynchronously, queries return immediately
- **Document lifecycle**: status tracking (pending, indexed, error)

## 🛠 Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.11+ · FastAPI · SSE · OpenAI · In-memory vector index |
| Frontend | React 19 · Vite · Tailwind CSS · EventSource API |

## 🚀 Quick Start

### Backend

```bash
cd backend
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Set OPENAI_API_KEY
uvicorn app.main:app --reload --port 8008
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173 — ingest documents live, watch streaming answers.

## 📦 Example

A minimal runnable example is in the `example/` folder:

```bash
cd example
python example.py
```

It simulates streaming tokens (in production you’d use SSE or WebSocket).

## 📖 What You'll Learn

1. Why incremental indexing is essential for production RAG
2. How to detect and handle document changes efficiently
3. Implementing SSE streaming for responsive user experience
4. Background task management in FastAPI
5. Handling concurrent reads/writes to the vector index

## 📋 Prerequisites

- Python 3.11+ and Node.js 18+
- Concepts from [Tutorial 05](https://github.com/kishore2797/rag-05-basic-rag-pipeline) (basic RAG pipeline)
- OpenAI API key (for streaming LLM generation)

## ✏️ Exercises

1. **Rapid ingestion test**: Add 10 documents in quick succession. Does the system queue them properly? Are all 10 searchable after processing?
2. **Update test**: Add a document, query it, update the document content, query again. Does the answer reflect the update?
3. **Concurrent stress test**: Send a query while a document is being ingested. Does the system handle concurrent read/write gracefully?
4. **Stream interruption**: Close the browser tab mid-stream. Does the server clean up the SSE connection properly?
5. **Latency comparison**: Measure time-to-first-token (streaming) vs. time-to-full-response (non-streaming). How much does perceived latency improve?

## ⚠️ Common Mistakes

| Mistake | Why It Happens | How to Fix |
|---------|---------------|------------|
| Updated documents return stale results | Old chunks weren't deleted before new ones were added | Delete all chunks with `document_id=X` before re-ingesting document X |
| SSE connection drops after 30 seconds | Proxy/load balancer timeout for long-lived connections | Configure your proxy (nginx, CloudFlare) for long SSE timeouts |
| Ingestion blocks query responses | Both share the same event loop | Use background tasks (`BackgroundTasks` in FastAPI) or a separate worker process |
| Memory grows unbounded | In-memory vector index + no cleanup for deleted docs | Implement garbage collection for deleted document vectors |

## 📚 Further Reading

- [FastAPI SSE Streaming](https://fastapi.tiangolo.com/advanced/custom-response/#streamingresponse) — Official FastAPI streaming docs
- [Server-Sent Events (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events) — SSE specification and browser API
- [OpenAI Streaming API](https://platform.openai.com/docs/api-reference/streaming) — How OpenAI's streaming works
- [Real-Time Data Indexing Patterns](https://www.pinecone.io/learn/real-time-rag/) — Pinecone's guide to live indexing

## ➡️ Next Steps

Head to **[Tutorial 15 — Cost Optimization](https://github.com/kishore2797/rag-15-cost-optimization)** to learn how to cut RAG costs by 50-80% without sacrificing quality.

---

<p align="center">
  <sub>Part of <a href="https://github.com/kishore2797/mastering-rag">Mastering RAG — From Zero to Production</a></sub>
</p>
