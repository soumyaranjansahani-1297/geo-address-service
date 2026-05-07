import logging

from fastapi import FastAPI

from .db_setup import Base, engine
from .api_routes import router


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Geo Address Service",
    description="Address Book API using FastAPI",
    version="1.0.0"
)


@app.get("/")
def health_check():
    logger.info("Health check endpoint called")

    return {
        "message": "Geo Address Service Running"
    }


app.include_router(router)