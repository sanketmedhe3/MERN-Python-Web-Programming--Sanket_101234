import asyncio

async def show_notification():
    print("Sending notification...")

    await asyncio.sleep(2)

    print("Notification sent...")

async def main():
    print("Before notification...")

    job = show_notification()

    print("After notification")

    await job

asyncio.run(main())
