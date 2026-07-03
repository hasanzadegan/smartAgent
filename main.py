from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Semantic Vehicle API",
    description="Test APIs with semantic descriptions so an AI agent can decide which methods to call and in what order."
)

class VehicleSearchRequest(BaseModel):
    plate: str

class OwnerRequest(BaseModel):
    vehicleId: int

class InsuranceRequest(BaseModel):
    vehicleId: int

@app.post("/search-vehicle")
def search_vehicle(req: VehicleSearchRequest):
    """
    Use this method first when the user provides a vehicle plate
    and needs any vehicle-related information.
    Returns vehicleId.
    """
    return {
        "vehicleId": 1001,
        "plate": req.plate,
        "model": "Toyota Camry"
    }

@app.post("/get-vehicle-owners")
def get_vehicle_owners(req: OwnerRequest):
    """
    Use this method when the user asks about vehicle owners.
    Requires vehicleId from search-vehicle.
    """
    return {
        "vehicleId": req.vehicleId,
        "owners": [
            {
                "ownerId": 501,
                "name": "Ali Ahmadi",
                "mobile": "09120000000"
            }
        ]
    }

@app.post("/get-vehicle-insurance")
def get_vehicle_insurance(req: InsuranceRequest):
    """
    Use this method when the user asks about vehicle insurance.
    Requires vehicleId from search-vehicle.
    Do not use this method for owner information.
    """
    return {
        "vehicleId": req.vehicleId,
        "insuranceCompany": "Iran Insurance",
        "validUntil": "2026-12-30"
    }
