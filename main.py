import os
from dotenv import load_dotenv
from soccer_agent import SoccerAnalysisAgent

# Load environment variables from .env file
load_dotenv()

def main():
    print("==================================================")
    print("⚽  AI Soccer Analyst Agent  ⚽")
    print("==================================================")
    print("Powered by LangChain, OpenAI, and Tavily")
    print("Type 'exit' to quit.\n")

    try:
        agent = SoccerAnalysisAgent()
    except ValueError as e:
        print(f"Configuration Error: {e}")
        print("Please ensure you have a .env file with OPENAI_API_KEY and TAVILY_API_KEY.")
        return

    while True:
        user_input = input("\nSearch for a Player or Team: ")
        
        if user_input.lower() in ['exit', 'quit', 'q']:
            print("Exiting...")
            break
        
        if not user_input.strip():
            continue

        print("\n🔍 Analyzing... (Checking SofaScore, Transfermarkt, FBref data)\n")
        result = agent.analyze(user_input)
        print(f"\n📝 **Report:**\n{result}")

if __name__ == "__main__":
    main()