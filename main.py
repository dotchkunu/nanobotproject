#!/usr/bin/env python3
"""Main entry point for Nanobot - Personal AI Agent"""

import os
import sys
from dotenv import load_dotenv

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from nanobot.core import Nanobot
from nanobot.utils import logger

def main():
    """Main function to run Nanobot"""
    
    # Load environment variables
    load_dotenv()
    
    # Get configuration from environment
    api_key = os.getenv("OPENAI_API_KEY") or os.getenv("ANTHROPIC_API_KEY")
    bot_name = os.getenv("BOT_NAME", "Nanobot")
    
    # Print banner
    print("""
    ╔══════════════════════════════════════════╗
    ║     🤖 NANOBOT - Personal AI Agent       ║
    ║     The Ultra-Lightweight Assistant      ║
    ╚══════════════════════════════════════════╝
    """)
    
    try:
        # Initialize and run bot
        bot = Nanobot(name=bot_name, api_key=api_key)
        bot.run()
        
    except KeyboardInterrupt:
        print("\n👋 Exiting...")
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        print(f"\n❌ Fatal error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()