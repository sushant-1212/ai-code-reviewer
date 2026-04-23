# AI Code Reviewer — Multi-Agent System

A production-grade autonomous code review pipeline built with 7 specialized AI agents powered by **Google Gemini (Free)**. Agents run in parallel to detect bugs, security vulnerabilities, and performance issues.

## Demo Output

```
$ python main.py --file sample_code.py --verbose

=======================================================
  AI Code Reviewer — Multi-Agent System
  Powered by Google Gemini (Free)
=======================================================
  Reviewing: sample_code.py

  Running agents in parallel... static... semantic... security... done.
  Validating findings... done.
  Generating optimizations... done.
  Synthesizing report... done.

  ISSUES FOUND
-------------------------------------------------------
  [CRIT] Hardcoded password 'admin123' found in source code
         Agent: security-agent | Line: 3

  [CRIT] SQL injection — user input concatenated directly into query
         Agent: security-agent | Line: 6

  [HIGH] Dangerous use of eval() on file input
         Agent: security-agent | Line: 15

  [HIGH] Off-by-one error: range(len(numbers) + 1) causes IndexError
         Agent: semantic-agent | Line: 11

  [MED]  Missing zero-division check in divide()
         Agent: semantic-agent | Line: 24

  OPTIMIZATION SUGGESTIONS
-------------------------------------------------------
  -> Replace O(n²) nested loop in find_duplicates() with set() — reduces to O(n)
  -> Use context manager (with open()) instead of open().read()
  -> Add type hints to all function signatures

-------------------------------------------------------
  TOTAL: 5 issues (2 critical) | 3 suggestions
  Time: 6.1s | Tokens used: 482
=======================================================
```

## Architecture

```
Code Input
    │
    ▼
Orchestrator Agent
    │
    ├─────────────────┬─────────────────┐
    ▼                 ▼                 ▼
Static Analyzer  Semantic Agent  Security Agent   ← PARALLEL
    │                 │                 │
    └─────────────────┴─────────────────┘
                      │
                      ▼
             Validator Agent     ← deduplicates, scores
                      │
                      ▼
            Optimizer Agent      ← performance suggestions
                      │
                      ▼
           Synthesizer Agent     ← final ranked report
```

## System Design Concepts

- **Parallel execution** — 3 agents run concurrently via `ThreadPoolExecutor`
- **Retry with backoff** — each agent retries 3× before graceful fallback
- **Confidence scoring** — Validator weighs findings from multiple agents
- **Conflict resolution** — Orchestrator handles contradicting outputs
- **Graceful degradation** — partial report if an agent fails permanently
- **Stateless agents** — each agent is independent and horizontally scalable

## Setup

### Requirements
- Python 3.9+
- Free Google Gemini API key from [aistudio.google.com](https://aistudio.google.com)

### Install

```bash
git clone https://github.com/YOUR_USERNAME/ai-code-reviewer
cd ai-code-reviewer
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# paste your Gemini API key into .env
```

### Run

```bash
# Review the included buggy sample
python main.py --file sample_code.py --verbose

# Review your own file
python main.py --file yourfile.py

# Export report
python main.py --file yourfile.py --output report.json
python main.py --file yourfile.py --output report.md
```

## Tech Stack

Python · Google Gemini API · concurrent.futures · python-dotenv · pytest · GitHub Actions

---
Built by [Sushant](https://github.com/YOUR_USERNAME) · Bennett University CSE
