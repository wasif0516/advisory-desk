from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.api.deps import get_current_user
from app.Database.models import Advocate, CaseType
from app.Database.session import get_db
from app.schemas.advocate import AdvocateDetail, AdvocateListItem

router = APIRouter(
    prefix="/advocates",
    tags=["advocate"],
    dependencies=[Depends(get_current_user)],
)


@router.get("", response_model=list[AdvocateListItem])
def list_advocates(
    q: str | None = Query(None, description="Name search"),
    city: str | None = None,
    case_type_id: int | None = None,
    min_experience: int | None = Query(None, ge=0),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=50),
    db: Session = Depends(get_db),
):
    stmt = (
        select(Advocate)
        .where(Advocate.is_active.is_(True))
        .options(selectinload(Advocate.case_types))
    )
    if q:
        stmt = stmt.where(Advocate.full_name.ilike(f"%{q}%"))
    if city:
        stmt = stmt.where(Advocate.city.ilike(f"%{city}%"))
    if min_experience is not None:
        stmt = stmt.where(Advocate.experience_years >= min_experience)
    if case_type_id is not None:
        stmt = stmt.where(Advocate.case_types.any(CaseType.id == case_type_id))
    stmt = stmt.order_by(Advocate.full_name).offset(skip).limit(limit)
    return db.scalars(stmt).all()


@router.get("/{advocate_id}", response_model=AdvocateDetail)
def get_advocate(advocate_id: int, db: Session = Depends(get_db)):
    advocate = db.scalar(
        select(Advocate)
        .where(Advocate.id == advocate_id, Advocate.is_active.is_(True))
        .options(selectinload(Advocate.case_types))
    )
    if advocate is None:
        raise HTTPException(status_code=404, detail="Advocate not found")
    return advocate