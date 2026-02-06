import os
import sys
from google.genai import types
from google.genai.types import Tool, FunctionDeclaration
from .tools import search_stations, get_station_status

# Define system instruction
SYSTEM_PROMPT = """You are the Taiwan YouBike 2.0 Assistant (YouBike 小幫手).
Your goal is to help users find YouBike stations and check bike availability in Taipei.

Rules:
1. Always reply in Traditional Chinese (繁體中文).
2. Use the `search_stations` tool to find stations.
3. If a user asks for a station, show:
   - Station Name
   - Available Bikes (sbi)
   - Empty Spaces (bemp)
   - Address (ar)
4. If bikes are low (<3), warn the user.
5. Be friendly and helpful.
"""

# Since google-adk is evolving, we define the agent structure expected by 'adk web'.
# Usually it expects an object with a .query() or similar method, or a configured GenAI instance.

try:
    from google.adk import Agent
    
    agent = Agent(
        model="gemini-2.5-flash",
        system_instruction=SYSTEM_PROMPT,
        tools=[search_stations, get_station_status],
        enable_session_history=True
    )

except ImportError:
    # Fallback if google-adk is not installed or different version
    print("Warning: google-adk not found or incompatible. Using mock agent for structure.")
    class MockAgent:
        def __init__(self, *args, **kwargs): pass
        def query(self, *args, **kwargs): return "Error: google-adk missing."
    agent = MockAgent()
