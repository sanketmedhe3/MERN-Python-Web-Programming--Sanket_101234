import asyncio

async def get_subjects():

    print("Loading subjects...")

    await asyncio.sleep(2)

    return ["Java", "NodeJS", "MongoDB"]

async def main():

    print("Program started")

    subjects = await get_subjects()

    print(subjects)

    print("Program finished")

asyncio.run(main())
