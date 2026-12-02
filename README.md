# RAG From Scratch

A small, hands-on project for building LLM agents that answer questions from a
local collection of Markdown notes. The project progresses from simple file
search tools to structured, cited answers and visible tool-call steps.

Retrieval is implemented with text search and file reads; this project does not
use embeddings or a vector database.

## What it does

The agents can:

- List Markdown files in `notes/`.
- Search note contents for relevant lines.
- Read bounded excerpts from a note.
- Answer questions using the retrieved evidence and provide citations.

The included corpus covers engineering, billing, incidents, architecture,
onboarding, customer support, data pipelines, and security policies.

## Requirements

- Python 3.10 or newer.
- An OpenAI API key to run the model-backed examples.
- `ripgrep` (`rg`) to run `production.py`.

The other search helpers use Python's standard library and do not require
`ripgrep`.

## Setup

From the project root, create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the project's Python dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install pydantic-ai nest-asyncio
```

`pydantic` is installed as a dependency of `pydantic-ai`.

### Configure the API key

Set `OPENAI_API_KEY` in the same terminal where you run an agent. For
PowerShell:

```powershell
$env:OPENAI_API_KEY = "your-api-key"
```

For macOS or Linux shells:

```bash
export OPENAI_API_KEY="your-api-key"
```

Do not commit API keys or other secrets.

### Install ripgrep (for `production.py`)

On Windows, install it with:

```powershell
winget install BurntSushi.ripgrep.MSVC
```

Alternatively, install ripgrep with your operating system's package manager.

## Run the examples

Run commands from the project root:

```powershell
python build_tools.py
python import_tools.py
```

These demonstrate the local file-search helpers and do not call an LLM.

The following scripts call an LLM and require `OPENAI_API_KEY`:

```powershell
python production.py
python structured_output.py
python streaming_steps.py
```

Each script specifies its model in the source code. Make sure the configured
model is available to your OpenAI account. `basic_agent.py` is a minimal agent
example; its model is currently an empty string, so configure a valid model in
that file before running it.

## Project layout

| Path | Purpose |
| --- | --- |
| `notes/` | Markdown knowledge base searched by the agents. |
| `utils/tools.py` | Python-based `list_files`, `grep`, and bounded `read_file` helpers. |
| `utils/streaming.py` | Formats tool-result events for the streaming example. |
| `build_tools.py` | Walkthrough of building file-listing, search, and read tools. |
| `import_tools.py` | Demonstrates importing and using the shared search tools. |
| `basic_agent.py` | Minimal agent example wired to the shared tools. |
| `structured_output.py` | Returns an answer with typed citations, including line numbers. |
| `streaming_steps.py` | Shows tool calls while an agent run is in progress. |
| `production.py` | More constrained search tools and a structured, cited answer. |

## Notes about retrieval

- Search is case-insensitive and operates on Markdown notes.
- `utils/tools.py` uses Python regular expressions for `grep`.
- `production.py` uses `ripgrep` and returns an explicit error if it is missing.
- File reads are limited to the `notes/` directory; `production.py` also caps
  reads at 200 lines.
- The production example caps an agent run at 20 requests.
