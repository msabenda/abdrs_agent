# abdrs_agent/__main__.py
from .core.agent import ABDRSAgent

def main():
    agent = ABDRSAgent()
    agent.start()

if __name__ == "__main__":
    main()