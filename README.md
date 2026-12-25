# PR Code Review Agent

Rule checks (hard-coded secrets, eval, bare except, shell=True, debug prints) on added lines, plus an LLM
review, for a pasted diff or a public GitHub pull request URL. Tested offline with a stubbed model.

    pip install -r requirements.txt
    python -m pytest
    git diff main | LLM_API_KEY=... python agent.py
    LLM_API_KEY=... uvicorn api:app
