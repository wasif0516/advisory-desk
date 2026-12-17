from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.Database import models  # noqa: F401
from app.Database.models import CaseType, HearingRule
from app.Database.session import SessionLocal
from app.rag.store import upsert_documents


def ingest():
    db = SessionLocal()
    ids, texts, metas = [], [], []
    try:
        case_types = db.scalars(
            select(CaseType).options(selectinload(CaseType.infos))
        ).all()
        for ct in case_types:
            for info in ct.infos:
                ids.append(f"case-{info.id}")
                texts.append(f"{info.title}\n{info.content}")
                metas.append({"source": f"Case Info > {ct.name} > {info.title}"})

        for rule in db.scalars(select(HearingRule)).all():
            ids.append(f"rule-{rule.id}")
            texts.append(f"{rule.title}\n{rule.content}")
            metas.append({"source": f"Hearing Rules > {rule.category} > {rule.title}"})
    finally:
        db.close()

    if ids:
        upsert_documents(ids, texts, metas)
    print(f"Ingested {len(ids)} documents.")


if __name__ == "__main__":
    ingest()