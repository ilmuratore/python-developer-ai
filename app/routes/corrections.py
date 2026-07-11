from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.correction_schema import CorrectionCreate, CorrectionRead
from app.services.correction_service import (
    create_correction,
    get_correction_by_id,
    get_corrections,
    get_corrections_by_target,
)

router = APIRouter(
    prefix="/corrections",
    tags=["Corrections"],
)


@router.post(
    "",
    response_model=CorrectionRead,
    status_code=status.HTTP_201_CREATED,
)
def create_new_correction(
    correction_data: CorrectionCreate,
    db: Session = Depends(get_db),
):
    return create_correction(
        db=db,
        correction_data=correction_data,
    )


@router.get(
    "",
    response_model=list[CorrectionRead],
)
def read_corrections(
    target: str | None = Query(default=None),
    db: Session = Depends(get_db),
):
    if target:
        return get_corrections_by_target(
            db=db,
            target=target,
        )

    return get_corrections(db=db)


@router.get(
    "/{correction_id}",
    response_model=CorrectionRead,
)
def read_correction(
    correction_id: int,
    db: Session = Depends(get_db),
):
    correction = get_correction_by_id(
        db=db,
        correction_id=correction_id,
    )

    if correction is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Correction not found",
        )

    return correction
