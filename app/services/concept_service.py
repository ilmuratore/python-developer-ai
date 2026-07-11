from sqlalchemy.orm import Session

from app.models.concept import Concept
from app.schemas.concept_schema import ConceptCreate, ConceptUpdate


def create_concept(db: Session, concept_data: ConceptCreate) -> Concept:
    concept = Concept(**concept_data.model_dump())

    db.add(concept)
    db.commit()
    db.refresh(concept)

    return concept


def get_concepts(db: Session) -> list[Concept]:
    return db.query(Concept).order_by(Concept.id.asc()).all()


def get_concept_by_id(db: Session, concept_id: int) -> Concept | None:
    return db.query(Concept).filter(Concept.id == concept_id).first()


def update_concept(
    db: Session,
    concept: Concept,
    concept_data: ConceptUpdate,
) -> Concept:
    update_data = concept_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(concept, field, value)

    db.commit()
    db.refresh(concept)

    return concept


def delete_concept(db: Session, concept: Concept) -> None:
    db.delete(concept)
    db.commit()
