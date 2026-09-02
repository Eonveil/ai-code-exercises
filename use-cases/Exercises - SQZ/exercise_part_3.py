import asyncio # Hint 1: What library do we need for asynchronous code?
import time

# Hint 2: What keyword makes a function asynchronous?
async def make_toast():
    print(f"[{time.strftime('%X')}] 🍞 Put bread in toaster...")
    
    # Hint 3: We need to pause and give control back for 2 seconds
    await asyncio.sleep(2) 
    
    print(f"[{time.strftime('%X')}] 🍞 Toast is finished!")
    return "Toast"

async def boil_water():
    print(f"[{time.strftime('%X')}] ☕ Turn on kettle...")
    await asyncio.sleep(3)
    print(f"[{time.strftime('%X')}] ☕ Water is boiling!")
    return "Tea"

async def prepare_breakfast():
    print("--- Beginning Breakfast ---")
    start_time = time.time()
    
    # Hint 4: We want to execute make_toast() and boil_water() at the exact same time.
    # What asyncio function is like Promise.all in Node?
    results = await asyncio.gather(
        make_toast(),
        boil_water()
    )
    
    end_time = time.time()
    print(f"--- Breakfast ready in {end_time - start_time:.2f} seconds! ---")
    print(f"Menu: {results}")

if __name__ == "__main__":
    # Hint 5: How do we launch the Event Loop and execute the main function?
    asyncio.run(prepare_breakfast())