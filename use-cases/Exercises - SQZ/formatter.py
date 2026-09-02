# The goal is to take a raw dictionary like {"temp_f": 75, "condition": "Sunny"}
# and return a clean string: "75°F and Sunny".

from unicodedata import category


def format_weather(raw_weather_dict):
    # Hint: Remember, you CANNOT use dot notation (raw_weather_dict.temp_f) in Python!
    # You must use bracket notation.
    temp = raw_weather_dict["temp_f"]
    condition = raw_weather_dict["condition"]
    
    return f"{temp}°F and {condition}"


def summarize_budget(raw_currency_dict):
    # AUTONOMY CHALLENGE: Dictionary Comprehensions
    # You have a dictionary of expenses: {"food": 50, "hotel": 150, "taxis": 30}
    # You want to create a NEW dictionary where a 10% tax is added to every value.
    # 
    # In Node you might do: Object.entries(expenses).reduce(...)
    # In Python, you do a Dictionary Comprehension: {key: value * 1.1 for key, value in dict.items()}
    
    expenses = {"food": 50, "hotel": 150, "taxis": 30}
    
    # Fill in the blank to multiply each cost by 1.1 (adding 10% tax)
    taxed_expenses = {category: cost * 1.1 for category, cost in expenses.items()}
    
    return taxed_expenses