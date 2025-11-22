"""
Main application entry point for Tourism Multi-Agent System
"""

from parent_agent import TourismParentAgent


def main():
    """Main interactive loop for the tourism system"""
    print("=" * 60)
    print("Travel Assistant - Premium Tourism Planning")
    print("=" * 60)
    print("\nYou are my Travel Assistant.")
    print("I want a beautifully simple, premium-quality travel experience.")
    print("\nEnter your travel request (or 'quit' to exit):")
    print("-" * 60)
    
    parent_agent = TourismParentAgent()
    
    while True:
        try:
            user_input = input("\n> ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\nSafe travels! ✈️")
                break
            
            if not user_input:
                continue
            
            # Process the request
            response = parent_agent.process_request(user_input)
            
            # Display response
            print(f"\n{response}\n")
            print("-" * 60)
            
        except KeyboardInterrupt:
            print("\n\nSafe travels! ✈️")
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}")
            print("Please try again.\n")


if __name__ == "__main__":
    main()

