from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from api.dependencies import get_db
from models import Notes
from schemas.notes import NoteResponse

router = APIRouter(prefix="/notes", tags=["notes"])


@router.get("", response_model=list[NoteResponse])
async def get_notes(limit: int = 10, db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(
            select(Notes).options(selectinload(Notes.user)).limit(limit)
        )

        notes = result.scalars().all()

        if not notes:
            return []

        response_data = []
        for note in notes:
            title_user = f"{note.title} - {note.user.login}"
            formatted_date = note.created_at.strftime("%d.%m.%Y")

            response_data.append(
                NoteResponse(
                    id=note.id,
                    title_user=title_user,
                    content=note.content,
                    formatted_date=formatted_date
                )
            )

        return response_data

    except Exception as ex:
        print(f"!!! ОШИБКА API: {ex}")
        raise HTTPException(
            status_code=500,
            detail={"error": "Ошибка при получении данных из базы"}
        )