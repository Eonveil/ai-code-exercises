import asyncio # Hint: What library do we need to make things sleep asynchronously?

# 1. Fill in the blanks for the Weather API Simulator
async def fetch_weather(city):
    print(f"📡 Fetching weather for {city}...")
    # Simulate a 2-second network delay
    await asyncio.sleep(2)
    
    # In Python, we return a Dictionary (like a JS Object)
    return {"city": city, "temp_f": 75, "condition": "Sunny"}

# 2. AUTONOMY CHALLENGE: Write the Currency API Simulator yourself!
# Requirements:
# - Name the function `fetch_currency` and make it async.
# - It should accept an `amount` (a number).
# - It should print "💸 Converting currency..."
# - It should pause asynchronously for 3 seconds.
# - It should return a dictionary like this: {"usd": amount, "euros": amount * 0.92}
# 
async def fetch_currency(amount):
    print("💸 Converting currency...")
    await asyncio.sleep(3)
    return {"usd": amount, "euros": amount * 0.92}
