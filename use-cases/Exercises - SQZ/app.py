import asyncio

# Hint 1: We need to import our functions from the other files!
# Remember, don't use '.py' in the import statement.
from api_client import fetch_currency, fetch_weather, exchange_rate 
from formatter import format_weather

async def main(city, budget):
    print(f"--- ✈️ Planning trip to {city} with ${budget} ---")
    
    # Hint 2: We want to run BOTH api fetch functions at the exact same time.
    # We must use await and the asyncio function that acts like Promise.all()
    results = await asyncio.gather(
        fetch_weather(city),
        fetch_currency(budget)
    )
    
    # The results variable is a List containing the two dictionaries returned by the APIs.
    raw_weather = results[0]
    raw_currency = results[1]
    
    # Hint 3: Pass the raw_weather dictionary into your formatter function
    clean_weather = format_weather(raw_weather)
    
    print("\n--- Results ---")
    print(f"Weather: {clean_weather}")
    print(f"Budget: €{raw_currency['euros']}") # Using bracket notation!

if __name__ == "__main__":
    # Hint 4: The Ignition Switch. Start the event loop and pass "Paris" and 500 to main().
    asyncio.run(main("Paris", 500))