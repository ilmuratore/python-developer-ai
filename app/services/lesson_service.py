from sqlalchemy.orm import Session

from app.models.lesson import Lesson
from app.schemas.lesson_schema import LessonCreate


def create_lesson(db: Session, lesson_data: LessonCreate) -> Lesson:
    lesson = Lesson(**lesson_data.model_dump())
    db.add(lesson)
    db.commit()
    db.refresh(lesson)
    return lesson


def get_lessons(db: Session) -> list[Lesson]:
    return db.query(Lesson).order_by(Lesson.id.asc()).all()


def get_lesson_by_id(db: Session, lesson_id: int) -> Lesson | None:
    return db.query(Lesson).filter(Lesson.id == lesson_id).first()
