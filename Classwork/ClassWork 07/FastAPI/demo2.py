from fastapi import FastAPI

app = FastAPI()

subjects = [
    {"id": 101, "title": "Java"},
    {"id": 102, "title": "NodeJS"},
    {"id": 103, "title": "MongoDB"}
]

@app.get("/")
def index():
    return {"message": "Student Subject Management System"}

@app.get("/subjects")
def get_subjects():
    return subjects
