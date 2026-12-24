import time

def fetch_greeting():
    time.sleep(2)
    return "Welcome to Python"

print("Program started")

greeting = fetch_greeting()

print(greeting)

print("Program finished")
