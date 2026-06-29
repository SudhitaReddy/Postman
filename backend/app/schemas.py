from pydantic import BaseModel


class CollectionCreate(BaseModel):
    name: str
    method: str
    url: str
    headers: str = ""
    body: str = ""


class CollectionResponse(CollectionCreate):
    id: int

    class Config:
        from_attributes = True