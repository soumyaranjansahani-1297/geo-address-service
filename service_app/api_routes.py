import logging

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status
)

from sqlalchemy.orm import Session

from .db_setup import SessionLocal
from .entity_models import AddressRecord
from .request_schemas import (
    AddressCreate,
    AddressResponse
)
from .geo_utils import calculate_distance


logger = logging.getLogger(__name__)

router = APIRouter(tags=["Address APIs"])


def get_database():
    database = SessionLocal()

    try:
        yield database

    finally:
        database.close()


@router.post(
    "/addresses",
    response_model=AddressResponse,
    status_code=status.HTTP_201_CREATED
)
def create_address(
    payload: AddressCreate,
    db: Session = Depends(get_database)
):
    try:
        new_address = AddressRecord(**payload.dict())

        db.add(new_address)
        db.commit()
        db.refresh(new_address)

        logger.info("New address created")

        return new_address

    except Exception as error:
        db.rollback()

        logger.error(str(error))

        raise HTTPException(
            status_code=500,
            detail="Failed to create address"
        )


@router.get(
    "/addresses",
    response_model=list[AddressResponse]
)
def get_all_addresses(
    db: Session = Depends(get_database)
):
    return db.query(AddressRecord).all()


@router.put(
    "/addresses/{address_id}",
    response_model=AddressResponse
)
def update_address(
    address_id: int,
    payload: AddressCreate,
    db: Session = Depends(get_database)
):
    existing_address = (
        db.query(AddressRecord)
        .filter(AddressRecord.id == address_id)
        .first()
    )

    if not existing_address:
        raise HTTPException(
            status_code=404,
            detail="Address not found"
        )

    existing_address.full_name = payload.full_name
    existing_address.city = payload.city
    existing_address.latitude = payload.latitude
    existing_address.longitude = payload.longitude

    db.commit()
    db.refresh(existing_address)

    logger.info(f"Address updated: {address_id}")

    return existing_address


@router.delete("/addresses/{address_id}")
def delete_address(
    address_id: int,
    db: Session = Depends(get_database)
):
    address = (
        db.query(AddressRecord)
        .filter(AddressRecord.id == address_id)
        .first()
    )

    if not address:
        raise HTTPException(
            status_code=404,
            detail="Address not found"
        )

    db.delete(address)
    db.commit()

    logger.info(f"Address deleted: {address_id}")

    return {
        "message": "Address deleted successfully"
    }


@router.get("/nearby-addresses")
def find_nearby_addresses(
    latitude: float,
    longitude: float,
    distance_km: float,
    db: Session = Depends(get_database)
):
    saved_addresses = db.query(AddressRecord).all()

    nearby_results = []

    for address in saved_addresses:

        calculated_distance = calculate_distance(
            latitude,
            longitude,
            address.latitude,
            address.longitude
        )

        if calculated_distance <= distance_km:

            nearby_results.append({
                "id": address.id,
                "full_name": address.full_name,
                "city": address.city,
                "distance_km": round(calculated_distance, 2)
            })

    return nearby_results