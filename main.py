from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World"}

@app.get("/data")
def get_data():
    return {
        "Service": "UPI",
        "Uptime": "100",
        "status": "available"
    }
