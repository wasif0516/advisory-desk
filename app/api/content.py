from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.api.deps import get_current_user
from app.Database.models import CaseType, HearingRule
from app.Database.session import get_db
from app.schemas.content import CaseTypeDetail, CaseTypeOut, HearingRuleOut

router = APIRouter(tags=["content"], dependencies=[Depends(get_current_user)])


@router.get("/case-types", response_model=list[CaseTypeOut])
def list_case_types(db: Session = Depends(get_db)):
    return db.scalars(select(CaseType).order_by(CaseType.name)).all()


@router.get("/case-types/{case_type_id}", response_model=CaseTypeDetail)
def get_case_type(case_type_id: int, db: Session = Depends(get_db)):
    case_type = db.scalar(
        select(CaseType)
        .where(CaseType.id == case_type_id)
        .options(selectinload(CaseType.infos))
    )
    if case_type is None:
        raise HTTPException(status_code=404, detail="Case type not found")
    case_type.infos.sort(key=lambda i: i.position)
    return case_type


@router.get("/hearing-rules", response_model=list[HearingRuleOut])
def list_hearing_rules(category: str | None = None, db: Session = Depends(get_db)):
    stmt = select(HearingRule)
    if category:
        stmt = stmt.where(HearingRule.category == category)
    stmt = stmt.order_by(HearingRule.category, HearingRule.position)
    return db.scalars(stmt).all()