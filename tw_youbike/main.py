import os
import sys
from dotenv import load_dotenv

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tw_youbike.agent import agent

def main():
    load_dotenv()
    if not os.getenv("GOOGLE_API_KEY"):
        print("Error: GOOGLE_API_KEY not found in environment.")
        return

    print("🚲 Taiwan YouBike 2.0 Agent (CLI) - Type 'exit' to quit")
    print("-------------------------------------------------------")
    
    # Initialize session if needed (depends on ADK implementation)
    # Assuming agent.chat() or agent.generate_content() pattern
    
    while True:
        try:
            user_input = input("You: ")
            if user_input.lower() in ["exit", "quit"]:
                break
                
            # ADK Agent usually has a simpler interface like chat or run
            # Adjust based on actual SDK signature
            if hasattr(agent, "chat"):
                 response = agent.chat(user_input)
                 print(f"Agent: {response.text if hasattr(response, 'text') else response}")
            elif hasattr(agent, "query"):
                 response = agent.query(user_input)
                 print(f"Agent: {response}")
            else:
                 print("Agent is not configured correctly.")
                 
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
