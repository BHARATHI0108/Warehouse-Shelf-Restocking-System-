from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import shutil

# ===== RFID + Database =====
from inventory_db import init_db
from rfid import add_stock, sell_stock, get_inventory

# ===== AI Shelf Detection =====
from cv_detection import detect_products
from prediction import predict_empty_time


# ==============================
# App Initialization
# ==============================

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize RFID inventory database
init_db()

UPLOAD_PATH = "temp.jpg"


# ==============================
# Shelf Stock Classification
# ==============================

def classify_stock(count):
    if count > 20:
        return "High"
    elif count > 10:
        return "Medium"
    elif count > 3:
        return "Low"
    else:
        return "Empty"


# ==============================
# AI Shelf Monitoring Endpoint
# ==============================

@app.post("/upload")
async def upload_image(file: UploadFile = File(...)):

    # Save uploaded shelf image
    with open(UPLOAD_PATH, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Computer vision detection
    count = detect_products(UPLOAD_PATH)

    # Stock classification
    status = classify_stock(count)

    # Prediction model
    prediction = predict_empty_time(count)

    return {
        "product_count": count,
        "status": status,
        "prediction": prediction
    }


# ==============================
# RFID Inventory APIs
# ==============================

@app.post("/rfid/add")
def rfid_add(pid: str, name: str, qty: int):
    add_stock(pid, name, qty)
    return {"message": "Stock added successfully"}

@app.post("/rfid/sell")
def rfid_sell(pid: str, qty: int):
    sell_stock(pid, qty)
    return {"message": "Stock updated after sale"}

@app.get("/inventory")
def inventory():
    return {"inventory": get_inventory()}


# ==============================
# Health Check
# ==============================

@app.get("/")
def home():
    return {"message": "Warehouse Shelf Monitoring + RFID Inventory API Running"}
@app.post("/rfid/sell")
def rfid_sell(pid: str, qty: int):
    msg = sell_stock(pid, qty)
    return {"message": msg}
