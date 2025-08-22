from datetime import datetime
from typing import Literal

from pydantic import BaseModel


class Task(BaseModel):
    id: int
    description: str
    status: Literal["todo", "in-progress", "done"]
    created_at: datetime
    updated_at: datetime
