from fastapi import FastAPI
from pydantic import BaseModel
from database import get_connection

app = FastAPI()


# Pydantic Model
class User(BaseModel):
    name: str
    email: str
    role: str


# Q4: Get All Users
@app.get("/users")
def get_users():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    cursor.close()
    conn.close()

    return users


# Common Function to Get Users by Role
def get_users_by_role(role):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM users WHERE role = %s",
        (role,)
    )

    users = cursor.fetchall()

    cursor.close()
    conn.close()

    return users


# Q5: Get Admins
@app.get("/admins")
def get_admins():
    return get_users_by_role("ADMIN")


# Q5: Get Staff
@app.get("/staff")
def get_staff():
    return get_users_by_role("STAFF")


# Q5: Get Students
@app.get("/students")
def get_students():
    return get_users_by_role("STUDENT")