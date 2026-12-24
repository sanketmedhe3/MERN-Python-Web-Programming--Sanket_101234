from fastapi import FastAPI

import time

app = FastAPI()

@app.get("/subjects")
def get_subjects():
    print("Subject request received")

    time.sleep(2)

    print("Subject request finished")

    return {
        "subjects": ["Java", "NodeJS", "MongoDB"]
    }
