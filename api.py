from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from functions.inventory_manager.main import fetch_merchant_inventory

app = FastAPI()

# Allow your website to talk to this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, James, we will restrict this to your domain
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/v1/inventory/{uid}")
async def get_inventory(uid: str):
    data = fetch_merchant_inventory(uid)
    return {"status": "success", "data": data}

