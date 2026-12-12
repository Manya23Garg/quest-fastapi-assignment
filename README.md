# Quest FastAPI Backend

A small FastAPI assignment that creates quests and retrieves them by ID. It includes a browser-based tester and automated API tests.

## Assignment requirements covered

- `POST /quests` creates a quest.
- `GET /quests/{quest_id}` retrieves a quest by ID.
- `hearts` is validated to allow only `1`, `2`, or `3`.
- Successful creation returns HTTP `201`.
- An unknown quest ID returns HTTP `404` with `{"detail": "Quest not found"}`.
- A browser tester is available at `/`.

## Requirements

- Python 3.10 or newer
- pip

## Run on Windows

Open Command Prompt or the VS Code terminal inside this project folder:

```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/ for the tester or http://127.0.0.1:8000/docs for interactive API documentation.

## Test

```powershell
python -m pytest -q
```

The tests cover successful creation, retrieval, unknown-ID 404, and invalid hearts below and above the allowed range.

## Manual browser test

1. Open the tester at `/`.
2. Enter a quest name and select 1, 2, or 3 hearts.
3. Click **Create Quest**. A successful response is HTTP 201 and the returned ID is filled into the retrieval field.
4. Click **Fetch Quest** to retrieve it (HTTP 200).
5. Try an ID that does not exist (for example, `999`) to see HTTP 404.

## API example

```http
POST /quests
Content-Type: application/json

{
  "name": "Find the hidden key",
  "hearts": 2
}
```

Example response:

```json
{
  "quest_id": 1,
  "name": "Find the hidden key",
  "hearts": 2
}
```

## Storage note

For this beginner assignment, quests are stored in memory and are cleared when the server restarts. A database is not required by the stated task.

## Project structure

```text
quest-fastapi-assignment/
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── static/
│       └── index.html
├── tests/
│   └── test_main.py
├── .gitignore
├── README.md
└── requirements.txt
```
