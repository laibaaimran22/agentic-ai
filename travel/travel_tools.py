# travel_tools.py
from agents import function_tool

@function_tool
def find_flights(destination: str) -> str:
    return f"Available flights to {destination} range from PKR 50,000 to PKR 70,000."

@function_tool
def recommend_hotels(destination: str) -> str:
    return f"Accommodation options in {destination} include Pearl Continental, Marriott, and various local guest houses."
