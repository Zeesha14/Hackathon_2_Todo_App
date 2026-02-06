"""
Main entry point for the Todo application.
"""

import sys
import os

# Add src directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from services.todo_service import TodoService
from cli.cli_interface import CLIInterface


def main():
    """Main application loop."""
    # Initialize service and CLI
    service = TodoService()
    cli = CLIInterface(service)

    # Show welcome message
    cli.show_welcome()

    # Main loop
    while True:
        user_input = cli.get_input()
        should_continue = cli.parse_command(user_input)

        if not should_continue:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
