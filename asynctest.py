import asyncio

# Define an asynchronous function (coroutine)
async def greet(name):
    print(f"Hello, {name}!")
    await asyncio.sleep(1)  # Simulate some asynchronous operation
    print(f"Goodbye, {name}!")

# Define the main asynchronous function that orchestrates other coroutines
async def main():
    print("Starting main program...")
    await greet("Alice")  # Await the completion of the 'greet' coroutine
    await greet("Bob")
    print("Main program finished.")

# Execute the main coroutine using asyncio.run()
if __name__ == "__main__":
    asyncio.run(main())