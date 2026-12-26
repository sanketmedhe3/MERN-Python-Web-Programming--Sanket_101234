from fastapi import FastAPI
import time
import asyncio

app = FastAPI()


# Q4: Synchronous GET API

@app.get("/courses/sync")
def courses_sync():

    print("Sync Request Started")

    time.sleep(3)

    print("Sync Request Completed")

    return {
        "courses": ["Python", "ReactJS", "MySQL"]
    }


# Q5: Asynchronous GET API

@app.get("/courses/async")
async def courses_async():

    print("Async Request Started")

    await asyncio.sleep(3)

    print("Async Request Completed")

    return {
        "courses": ["Python", "ReactJS", "MySQL"]
    }