from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.concept_schema import ConceptCreate, ConceptRead, ConceptUpdate
from app.services.concept_service import (
    create_concept,
    delete_concept,
    get_concept_by_id,
    get_concepts,
    update_concept,
)

router = APIRouter(
    prefix="/concepts",
    tags=["Concepts"],
)


@router.post(
    "",
    response_model=ConceptRead,
    status_code=status.HTTP_201_CREATED,
)
def create_new_concept(
    concept_data: ConceptCreate,
    db: Session = Depends(get_db),
):
    return create_concept(db=db, concept_data=concept_data)


@router.get(
    "",
    response_model=list[ConceptRead],
)
def read_concepts(db: Session = Depends(get_db)):
    return get_concepts(db=db)


@router.get(
    "/{concept_id}",
    response_model=ConceptRead,
)
def read_concept(
    concept_id: int,
    db: Session = Depends(get_db),
):
    concept = get_concept_by_id(db=db, concept_id=concept_id)

    if concept is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Concept not found",
        )

    return concept


@router.put(
    "/{concept_id}",
    response_model=ConceptRead,
)
def update_existing_concept(
    concept_id: int,
    concept_data: ConceptUpdate,
    db: Session = Depends(get_db),
):
    concept = get_concept_by_id(db=db, concept_id=concept_id)

    if concept is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Concept not found",
        )

    return update_concept(
        db=db,
        concept=concept,
        concept_data=concept_data,
    )


@router.delete(
    "/{concept_id}",
    status_code=status.HTTP_200_OK,
)
def delete_existing_concept(
    concept_id: int,
    db: Session = Depends(get_db),
):
    concept = get_concept_by_id(db=db, concept_id=concept_id)

    if concept is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Concept not found",
        )

    delete_concept(db=db, concept=concept)

    return {
        "message": "Concept deleted successfully",
        "concept_id": concept_id,
    }
