#!/usr/bin/env python3
"""
RAG Tutorial 14 — Real-Time RAG with Streaming
Minimal example: simulate streaming tokens to the client (generator).
Run: python example.py (no extra deps)
"""
def stream_answer(tokens: list[str]):
    """Simulate LLM streaming: yield tokens one by one."""
    for t in tokens:
        yield t


def main():
    # Simulated token stream (in production: LLM stream with context)
    mock_tokens = ["RAG ", "combines ", "retrieval ", "and ", "generation."]
    print("Streamed answer:", end=" ")
    for token in stream_answer(mock_tokens):
        print(token, end="", flush=True)
    print()
    print("\n→ In a real app you'd use SSE or WebSocket to send each token to the frontend.")


if __name__ == "__main__":
    main()
