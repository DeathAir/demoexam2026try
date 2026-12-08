from pydantic import BaseModel


class NoteResponse(BaseModel):
    id: int
    title_user: str
    content: str
    formatted_date: str