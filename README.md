# Debate Crew

A CrewAI-powered debate where two agents argue for and against a motion over multiple rounds, with a judge calling STOP when the debate is complete.

## How it works

- **Debater 1** argues in favour of the motion
- **Debater 2** argues against it, directly countering Debater 1's argument each round
- Both debaters see the full history of previous rounds
- The **Judge** monitors after each round, calls STOP after all rounds are done, then delivers a final verdict

## Setup

### 1. Install dependencies

Requires Python `>=3.10 <3.14` and [uv](https://docs.astral.sh/uv/).

```bash
pip install crewai
cd debate
crewai install
```

### 2. Configure environment

```bash
cp .env.example .env
```

Edit `.env`:

```env
# Required for OpenAI models
OPENAI_API_KEY=your_openai_api_key_here

# Model — include the provider prefix
MODEL=openai/gpt-4o-mini

# Debate settings
MOTION=AGI is the tower of Babel all over again
MAX_ROUNDS=3
```

### 3. Run

```bash
crewai run
```

Output files are saved to `output/` after each run.

## Using Ollama (local, no API key)

1. [Install Ollama](https://ollama.com) and pull a model:
   ```bash
   ollama pull qwen3:latest
   ```
2. In `.env` set:
   ```env
   MODEL=ollama/qwen3:latest
   ```
   No `OPENAI_API_KEY` needed.
