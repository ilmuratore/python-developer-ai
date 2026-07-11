from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.lesson import Lesson
from app.schemas.lesson_schema import LessonCreate, LessonRead
from app.services.lesson_service import create_lesson, get_lesson_by_id, get_lessons

router = APIRouter(prefix="/lessons", tags=["Lessons"])


@router.post("", response_model=LessonRead, status_code=status.HTTP_201_CREATED)
def create_new_lesson(
    lesson_data: LessonCreate,
    db: Session = Depends(get_db),
) -> Lesson:
    return create_lesson(db=db, lesson_data=lesson_data)


@router.get("", response_model=list[LessonRead])
def read_lessons(db: Session = Depends(get_db)) -> list[Lesson]:
    return get_lessons(db=db)


@router.get("/{lesson_id}", response_model=LessonRead)
def read_lesson(
    lesson_id: int,
    db: Session = Depends(get_db),
) -> Lesson:
    lesson = get_lesson_by_id(db=db, lesson_id=lesson_id)
    if lesson is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Lesson not found",
        )
    return lesson
