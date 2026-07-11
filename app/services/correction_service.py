from sqlalchemy.orm import Session

from app.models.correction import Correction
from app.schemas.correction_schema import CorrectionCreate


def create_correction(
    db: Session,
    correction_data: CorrectionCreate,
) -> Correction:
    correction = Correction(**correction_data.model_dump())

    db.add(correction)
    db.commit()
    db.refresh(correction)

    return correction


def get_corrections(db: Session) -> list[Correction]:
    return db.query(Correction).order_by(Correction.id.asc()).all()


def get_correction_by_id(
    db: Session,
    correction_id: int,
) -> Correction | None:
    return db.query(Correction).filter(Correction.id == correction_id).first()


def get_corrections_by_target(
    db: Session,
    target: str,
) -> list[Correction]:
    return (
        db.query(Correction)
        .filter(Correction.target.ilike(f"%{target}%"))
        .order_by(Correction.id.asc())
        .all()
    )
