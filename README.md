# multi-agent-debate

A **multi-agent system** where LLM agents argue opposing sides of a topic, challenge each other's claims, and a judge agent delivers a final verdict. A hands-on exploration of agent-to-agent communication, structured reasoning, and LLM evaluation.

## How it works

```
Topic: "Is RAG better than fine-tuning for production LLMs?"
                    │
                    ▼
         ┌──────────────────┐
         │  Debate Manager  │  assigns roles, controls turns
         └──────┬───────────┘
                │
        ┌───────┴────────┐
        │                │
  ┌─────▼─────┐    ┌─────▼─────┐
  │  Agent A  │    │  Agent B  │
  │  (PRO)    │◄──►│  (CON)    │  agents see each other's arguments
  └─────┬─────┘    └─────┬─────┘
        │                │
        └───────┬────────┘
                │
         ┌──────▼───────┐
         │  Judge Agent │  scores arguments, declares winner
         └──────────────┘
```

Each round, both agents:
1. Make their argument
2. Read the opponent's argument
3. Issue a rebuttal

After N rounds, the Judge scores on: factual accuracy, logical coherence, persuasiveness, and use of evidence.

## Features

- Configurable number of debate rounds
- Agents maintain memory of previous arguments within the debate
- Judge provides structured scoring with reasoning, not just a verdict
- Works with any debatable topic — just pass it as a string
- Optional **moderator** mode: a third agent fact-checks claims in real time
- Full debate transcript saved as structured JSON

## Tech stack

`LangChain` · `OpenAI GPT-4o` · `Pydantic v2` · `Rich` (terminal output)

## Project structure

```
multi-agent-debate/
├── src/
│   ├── agents/
│   │   ├── debater.py          # pro/con argument agent
│   │   ├── judge.py            # scoring and verdict agent
│   │   └── moderator.py        # optional fact-checker agent
│   ├── debate.py               # orchestrates the full debate loop
│   ├── schemas.py              # Pydantic models for turns, scores
│   └── cli.py                  # run from terminal
├── examples/
│   └── run_debate.py
├── requirements.txt
└── .gitignore
```

## Setup

```bash
pip install -r requirements.txt
export OPENAI_API_KEY=...

python -m src.cli --topic "Should AI systems require explainability by default?" --rounds 3
```

## Sample output

```
TOPIC: Should AI systems require explainability by default?
ROUNDS: 3

--- Round 1 ---
PRO: Explainability is essential for trust, accountability, and regulatory compliance...
CON: Mandatory explainability imposes constraints that harm model performance...

--- Round 2 ---
PRO (rebuttal): The performance trade-off is overstated; post-hoc methods like SHAP...
CON (rebuttal): SHAP and LIME provide local approximations, not true model transparency...

--- Round 3 ---
[...]

--- JUDGE VERDICT ---
PRO score: 7.8 / 10  (strong regulatory argument, weaker on technical trade-offs)
CON score: 8.1 / 10  (compelling technical case, weaker on societal impact)
Winner: CON
Reasoning: The CON side presented more concrete evidence on the accuracy-explainability
trade-off, while PRO relied more on general principles...
```
