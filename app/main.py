from pathlib import Path
from typing import Dict

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

app = FastAPI(
    title="Quest API",
    description="A small FastAPI backend for creating and retrieving quests.",
    version="1.0.0",
)


class QuestCreate(BaseModel):
    """Fields required to create a quest."""

    name: str = Field(min_length=1, max_length=100, description="Name of the quest")
    hearts: int = Field(ge=1, le=3, description="Number of hearts (must be 1, 2, or 3)")


class Quest(BaseModel):
    """Quest returned by the API."""

    quest_id: int
    name: str
    hearts: int


# Simple in-memory storage is enough for this assignment.
# Data is cleared whenever the application is restarted.
quests: Dict[int, Quest] = {}
next_quest_id = 1


@app.get("/", include_in_schema=False)
def home():
    """Serve the small browser interface used to test the API."""
    html_file = Path(__file__).parent / "static" / "index.html"
    return FileResponse(html_file)


@app.post("/quests", response_model=Quest, status_code=201)
def create_quest(quest_data: QuestCreate):
    """Create a quest after validating that hearts is between 1 and 3."""
    global next_quest_id

    new_quest = Quest(
        quest_id=next_quest_id,
        name=quest_data.name.strip(),
        hearts=quest_data.hearts,
    )
    quests[next_quest_id] = new_quest
    next_quest_id += 1
    return new_quest


@app.get("/quests/{quest_id}", response_model=Quest)
def get_quest(quest_id: int):
    """Return one quest, or HTTP 404 when its ID does not exist."""
    quest = quests.get(quest_id)
    if quest is None:
        raise HTTPException(status_code=404, detail="Quest not found")
    return quest
