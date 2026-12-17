from pydantic import BaseModel


class CaseTypeOut(BaseModel):
    id: int
    name: str
    description: str | None = None

    model_config = {"from_attributes": True}


class CaseInfoOut(BaseModel):
    id: int
    title: str
    content: str
    position: int

    model_config = {"from_attributes": True}


class CaseTypeDetail(CaseTypeOut):
    infos: list[CaseInfoOut] = []


class HearingRuleOut(BaseModel):
    id: int
    category: str
    title: str
    content: str
    position: int

    model_config = {"from_attributes": True}