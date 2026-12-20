# CodePulse

CodePulse turns your Codeforces submission history into an actionable weak-tag analytics dashboard, a capped spaced-repetition upsolving queue powered by SM-2, and a structured mistake log.

## Problem Statement

Competitive programmers often solve hundreds of problems on Codeforces without systematically tracking which algorithmic tags cause repeated failures, which unsolved contest problems should be upsolved first, or why past attempts failed. CodePulse centralizes submission history into a focused workflow so you practice weak areas deliberately without burning out on an unbounded backlog.

## Core Features

- **Incremental Codeforces Sync**: Pulls submission history via the Codeforces `user.status` API and tracks only new submissions after initial import.
- **Weak-Tag Analytics**: Aggregates verdicts, acceptance rates, and failure patterns by problem tag and rating band.
- **Capped SM-2 Upsolve Queue**: Schedules unsolved or struggled problems with the SuperMemo 2 (SM-2) algorithm and enforces a daily review cap to keep upsolving sustainable.
- **AI Mistake Notes**: Captures failure categories (e.g., edge cases, time limit, wrong greedy, implementation bug) and concise takeaway notes per problem.

### SuperMemo 2 (SM-2) Upsolve Queue

SM-2 stands for **SuperMemo 2**, a spaced-repetition algorithm created by Piotr Woźniak in 1987. CodePulse uses it to schedule when to re-solve or review failed and struggled Codeforces problems based on a recall rating from `0–5`:

- **Easy recall (`5`)**: Expands review intervals (`1d → 6d → 15d → ~1 month`).
- **Struggled (`< 3`)**: Resets the review interval back to `1d`.
- **Daily cap**: Capped at `3 problems/day` so overdue reviews don't pile up.

## Tech Stack

- **Backend**: Python, FastAPI, Uvicorn, Requests, python-dotenv
- **Frontend**: React (Vite), Vanilla CSS
- **Database**: MongoDB (configurable via `.env`)

## Folder Structure

```text
codepulse/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   └── services/
│   │       └── codeforces.py
│   ├── requirements.txt
│   ├── .env.example
│   └── test_cf_api.py
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── App.css
│   │   ├── App.jsx
│   │   ├── index.css
│   │   └── main.jsx
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── .gitignore
└── README.md
```

## Local Run Instructions

### 1. Backend

```bash
cd backend
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Verify the health endpoint at `http://localhost:8000/health` (`{"status": "ok"}`).

To test the Codeforces API helper directly:

```bash
python test_cf_api.py <your_cf_handle>
```

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

The Vite dev server runs on `http://localhost:5173`.
