from sqlalchemy import select

from app.Database import models
from app.Database.models import Advocate, CaseInfo, CaseType, HearingRule
from app.Database.session import Base, SessionLocal, engine

Base.metadata.create_all(bind=engine)


def seed():
    db = SessionLocal()
    try:
        if db.scalar(select(CaseType)):
            print("Already seeded, skipping.")
            return

        criminal = CaseType(name="Criminal", description="Sample description")
        family = CaseType(name="Family", description="Sample description")
        property_ = CaseType(name="Property", description="Sample description")
        db.add_all([criminal, family, property_])
        db.flush()

        db.add_all([
            CaseInfo(case_type_id=criminal.id, title="Sample: overview",
                     content="Replace with content from an official source.", position=1),
            CaseInfo(case_type_id=family.id, title="Sample: overview",
                     content="Replace with content from an official source.", position=1),
        ])

        db.add_all([
            HearingRule(category="General", title="Sample: arrive on time",
                        content="Replace with rules from an official source.", position=1),
        ])

        db.add_all([
            Advocate(full_name="Sample Advocate One", city="Hyderabad",
                     experience_years=8, languages="English, Hindi, Telugu",
                     bio="Sample profile for testing.", phone="9000000001",
                     email="advocate1@example.com", case_types=[criminal, family]),
            Advocate(full_name="Sample Advocate Two", city="Mumbai",
                     experience_years=12, languages="English, Hindi",
                     bio="Sample profile for testing.", phone="9000000002",
                     email="advocate2@example.com", case_types=[property_]),
        ])
        db.commit()
        print("Seeded.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()