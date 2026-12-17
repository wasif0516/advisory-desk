from pydantic import BaseModel, EmailStr

from app.schemas.content import CaseTypeOut


class AdvocateListItem(BaseModel):
    id: int
    full_name: str
    city: str
    experience_years: int
    photo_url: str | None = None
    case_types: list[CaseTypeOut] = []

    model_config = {"from_attributes": True}


class AdvocateDetail(AdvocateListItem):
    languages: str | None = None
    bio: str | None = None
    phone: str | None = None
    email: EmailStr | None = None