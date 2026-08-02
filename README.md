# ollama-chatbot

A minimal interactive chatbot running on Ollama's local LLM runtime. No API keys, no network calls, no token costs -- just a terminal-based conversation loop against a locally hosted model.

## What It Does

- Infinite REPL loop: type a message, get a response, repeat. Type `end` to exit and print the full conversation history.
- Maintains a growing `message_history` list so the model has access to the full context window across turns.
- Uses qwen3:0.6b by default -- a compact model that runs comfortably on consumer hardware while maintaining reasonable response quality for assistant-style interactions.
- GPU acceleration enabled by default (`num_gpu=99` to request maximum GPU layers).

## Architecture

The core loop is straightforward:

1. Initialize a `message_history` with a single system prompt defining the assistant's behavior ("answer concisely and correctly").
2. Read user input from stdin.
3. Append the user message to history.
4. Call `ollama.chat()` with the full history.
5. Append the assistant response to history.
6. Repeat.

This is the simplest possible implementation of a conversational agent that preserves context. There is no RAG, no tool use, no streaming -- just the fundamental chat-completion loop that underlies every more complex LLM application.

The `Options` object is configured for GPU inference with `low_vram=False`, meaning Ollama will attempt to load as many model layers onto the GPU as possible. On a machine without a GPU, Ollama falls back to CPU automatically.

## Setup

```bash
# Install Ollama: https://ollama.com
ollama pull qwen3:0.6b

# Install Python dependency
pip install ollama

# Run
python simple_chatbot.py
```

## Requirements

- Python 3.10+
- [Ollama](https://ollama.com) running locally
- `qwen3:0.6b` model pulled (or change the model string in `send_message()`)
- `ollama` Python package

## Key Technical Decisions

**Why qwen3:0.6b.** At 600M parameters, this model starts near-instantly on consumer hardware and generates responses with minimal latency. For an interactive chatbot where response speed shapes the user experience, a smaller model that responds in under a second beats a larger model that takes several seconds per turn. The system prompt constrains it to concise answers, which plays to the strengths of smaller models (short generations) while avoiding their main weakness (long-form coherence).

**Why no streaming.** Streaming adds complexity -- partial message handling, buffer management, interrupt logic -- without changing the fundamental behavior of a chat loop. For a reference implementation that demonstrates the core pattern, synchronous `chat()` keeps the code at 38 lines and makes the control flow trivially debuggable. Streaming can be added as a feature flag later without restructuring anything.

**Why accumulate history instead of maintaining a sliding window.** A sliding window adds complexity (token counting, truncation logic) that isn't necessary for short interactive sessions. If a conversation grows long enough to hit the model's context limit, Ollama handles the overflow gracefully on its side. The explicit tradeoff: simplicity of implementation over memory efficiency for very long sessions.
