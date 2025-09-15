from fastapi import FastAPI
from crud import router as crud_router   # ✅ Import router from crud.py

app = FastAPI(title="To-Do List API", version="1.0")

# Root endpoint
@app.get("/")
def read_root():
    return {"message": "Welcome to the To-Do List API 🚀"}

# Include CRUD routes
app.include_router(crud_router)
