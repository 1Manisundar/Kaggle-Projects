import os
import sys
from dotenv import load_dotenv
from src.ui.cli import start_cli

def main():
    load_dotenv()
    start_cli()

if __name__ == "__main__":
    main()
