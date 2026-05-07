from pydantic import BaseModel, Field


class AddressCreate(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=100)
    city: str = Field(..., min_length=2, max_length=100)

    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)


class AddressResponse(AddressCreate):
    id: int

    class Config:
        orm_mode = True