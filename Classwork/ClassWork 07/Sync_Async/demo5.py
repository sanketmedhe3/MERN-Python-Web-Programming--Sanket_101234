from fastapi import FastAPI

import asyncio

app = FastAPI()

@app.get("/subjects")
async def get_subjects():
    print("Subject request received")

    await asyncio.sleep(4)

    print("Subject request finished")

    return {
        "subjects": ["Java", "NodeJS", "MongoDB"]
    }
