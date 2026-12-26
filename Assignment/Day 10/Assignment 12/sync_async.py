
import time

# Q1: Synchronous Function

def get_courses():
    print("Fetching courses...")
    time.sleep(3)

    return ["Python", "ReactJS", "MySQL"]


print("Application Started")

courses = get_courses()
print("Courses:", courses)

print("Application Completed")

import asyncio

# Q2: Asynchronous Function

async def get_faculty():
    print("Fetching faculty information...")
    await asyncio.sleep(3)

    return ["Amit", "Rahul", "Sneha"]


async def main():
    faculty = await get_faculty()
    print("Faculty:", faculty)


asyncio.run(main())
# Q3: Sequential and Concurrent Execution

async def get_course_data():
    await asyncio.sleep(3)
    return ["Python", "ReactJS", "MySQL"]


async def get_faculty_data():
    await asyncio.sleep(2)
    return ["Amit", "Rahul", "Sneha"]


async def get_schedules():
    await asyncio.sleep(4)
    return ["09:00 AM", "11:00 AM", "02:00 PM"]


async def execution_main():

    # Sequential Execution
    print("\nSequential Execution Started")
    start = time.time()

    courses = await get_course_data()
    faculty = await get_faculty_data()
    schedules = await get_schedules()

    print("Courses:", courses)
    print("Faculty:", faculty)
    print("Schedules:", schedules)

    print("Sequential Time:", round(time.time() - start, 2))

    # Concurrent Execution
    print("\nConcurrent Execution Started")
    start = time.time()

    task1 = asyncio.create_task(get_course_data())
    task2 = asyncio.create_task(get_faculty_data())
    task3 = asyncio.create_task(get_schedules())

    results = await asyncio.gather(task1, task2, task3)

    print("Courses:", results[0])
    print("Faculty:", results[1])
    print("Schedules:", results[2])

    print("Concurrent Time:", round(time.time() - start, 2))


asyncio.run(execution_main())