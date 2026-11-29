# Day 3 Task — Sweet Crumbs Home Bakery Assistant

This project contains only **two files**:

```text
Day 3 Task/
├── task.py
└── README.md
```

## Included work

1. Improved `SYSTEM` prompt for Sweet Crumbs Home Bakery.
2. LangChain + Groq chatbot.
3. Chat history for the current session.
4. Ten customer tests embedded inside `task.py` (no CSV file needed).
5. Test runner that prints PASS/FAIL and calculates the pass rate.
6. Temperature experiment: two runs at 0.3 and two runs at 1.0.
7. Three examples: plain code, LLM call, and agent.
8. Two Python functions prepared for Day 4:
   - `price_lookup(item, quantity)`
   - `availability_check(order_date, hours_notice)`

## Bakery details

| Detail | Information |
|---|---|
| Plum cake | Rs 500 |
| Chocolate cake | Rs 650 |
| Cupcake | Rs 80 each |
| Eggless cakes | Available |
| Advance notice | At least 24 hours |
| Delivery | Check with the owner |

## Run on Windows

Open this folder in VS Code.

### 1. Install packages

```powershell
python -m pip install langchain langchain-core langchain-groq
```

### 2. Set your Groq API key

```powershell
$env:GROQ_API_KEY="YOUR_REAL_GROQ_API_KEY"
```

Use your own key. Never put the real key in `task.py` or upload it to GitHub.

### 3. Run

```powershell
python task.py
```

Inside the program, type:

- `test` — runs all 10 customer tests.
- `experiment` — compares temperatures 0.3 and 1.0, with two runs each.
- `examples` — displays the three agent-or-not examples.
- `quit` — exits.

You can also ask normal bakery questions.

## Test and experiment results

Run the tests with your own Groq API key and record the pass rates printed by
the program. The actual results depend on live model responses; do not invent
or assume a pass rate.

## Day 3 vs Day 4

This is a LangChain LLM chain with chat history. It is not yet an autonomous
tool-using agent. The two Python functions are included and ready to be
connected as tools in Day 4.

## Upload to your existing ML GitHub repository

Your final repository structure should be:

```text
Your-ML-Repository/
└── Day 3 Task/
    ├── task.py
    └── README.md
```

Open your existing ML repository, open/create the `Day 3 Task` folder,
choose **Add file → Upload files**, upload these two files, and commit.
