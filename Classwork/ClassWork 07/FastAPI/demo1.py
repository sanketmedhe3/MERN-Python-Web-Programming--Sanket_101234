# Import
from fastapi import FastAPI

# Create App
app = FastAPI()

# Call API
@app.get("/")
def show_welcome():
    return {"message": "Hello, Welcome To Python Class"}
