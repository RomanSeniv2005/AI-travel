from fastapi import FastAPI

from app.api.destinations import router as destinations_router
from app.api.flights import router as flights_router
from app.api.hotels import router as hotels_router
from app.api.travel import router as travel_router
from app.api.weather import router as weather_router

app = FastAPI(
    title="AI Travel Agent API",
    description="Backend API for a production-style AI Travel Agent",
    version="0.1.0",
)


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "ai-travel-agent-api",
    }

app.include_router(travel_router)
app.include_router(destinations_router)
app.include_router(flights_router)
app.include_router(hotels_router)
app.include_router(weather_router)
