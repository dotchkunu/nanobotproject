"""Core Nanobot class - Main AI Agent Logic"""
import re
from typing import Optional, List, Dict
from .tools import ToolExecutor
from .utils import logger

class Nanobot:
    """Main Nanobot AI Agent Class"""
    
    def __init__(self, name: str = "Nanobot", api_key: Optional[str] = None):
        self.name = name
        self.api_key = api_key
        self.tool_executor = ToolExecutor()
        self.running = False
        self.command_history = []
        
        logger.info(f"🤖 {self.name} initialized successfully!")
    
    def run(self):
        """Main execution loop"""
        self.running = True
        print(f"\n{'='*50}")
        print(f"🤖 {self.name} - Personal AI Agent")
        print(f"{'='*50}")
        print("Commands: 'help', 'exit', 'quit'")
        print(f"{'='*50}\n")
        
        while self.running:
            try:
                user_input = input("You: ").strip()
                
                if not user_input:
                    continue
                
                self.command_history.append(user_input)
                
                # Handle special commands
                if user_input.lower() in ['exit', 'quit', 'bye']:
                    self._handle_exit()
                    break
                elif user_input.lower() == 'help':
                    self._show_help()
                    continue
                elif user_input.lower() == 'history':
                    self._show_history()
                    continue
                
                # Process normal input
                response = self.process_input(user_input)
                print(f"\n🤖 {self.name}: {response}\n")
                
            except KeyboardInterrupt:
                print("\n\n⚠️ Interrupted by user")
                self._handle_exit()
                break
            except Exception as e:
                logger.error(f"Error: {e}")
                print(f"\n❌ Error: {e}\n")
    
    def process_input(self, user_input: str) -> str:
        """Process user input with pattern priority (allow > deny)"""
        # Check allow patterns first (priority)
        allowed, pattern = self.tool_executor.check_allowed_patterns(user_input)
        
        if allowed:
            logger.info(f"✅ Allow pattern matched: {pattern}")
            return self.execute_command(user_input)
        else:
            # Check deny patterns
            denied, pattern = self.tool_executor.check_deny_patterns(user_input)
            if denied:
                logger.warning(f"❌ Deny pattern matched: {pattern}")
                return f"⚠️ Command denied by security policy: '{user_input[:50]}'"
            else:
                return f"ℹ️ Command not recognized. Type 'help' for available commands."
    
    def execute_command(self, command: str) -> str:
        """Execute allowed commands"""
        command_lower = command.lower()
        
        # Basic command handlers
        if command_lower.startswith('echo'):
            message = command[4:].strip() if len(command) > 4 else ""
            return f"Echo: {message}" if message else "Echo: (empty)"
        
        elif command_lower.startswith('run'):
            task = command[3:].strip() if len(command) > 3 else ""
            return self.tool_executor.execute(task)
        
        elif command_lower.startswith('status'):
            return f"✅ {self.name} is running. {len(self.command_history)} commands executed."
        
        elif 'hello' in command_lower or 'hi' in command_lower:
            return f"Hello! I'm {self.name}, your AI assistant. How can I help?"
        
        elif 'time' in command_lower:
            from datetime import datetime
            return f"Current time: {datetime.now().strftime('%H:%M:%S')}"
        
        elif 'date' in command_lower:
            from datetime import datetime
            return f"Today's date: {datetime.now().strftime('%Y-%m-%d')}"
        
        else:
            return f"Executed: {command}"
    
    def _show_help(self):
        """Display help information"""
        help_text = f"""
📚 {self.name} - Available Commands:
{'='*40}

🔹 BASIC COMMANDS:
  help          - Show this help menu
  exit/quit     - Exit the bot
  history       - Show command history

🔹 TALK TO BOT:
  hello / hi    - Greet the bot
  echo <text>   - Bot will repeat your text
  status        - Check bot status

🔹 UTILITIES:
  time          - Show current time
  date          - Show current date

🔹 EXECUTION (Allow patterns):
  run <task>    - Execute a task
  *Anything matching allow_patterns will be executed*

📌 Pattern Priority: Allow patterns have priority over deny patterns
        """
        print(help_text)
    
    def _show_history(self):
        """Show command history"""
        if not self.command_history:
            print("📝 No commands in history yet.")
        else:
            print("\n📝 Command History:")
            for i, cmd in enumerate(self.command_history[-10:], 1):
                print(f"  {i}. {cmd}")
    
    def _handle_exit(self):
        """Clean exit handler"""
        self.running = False
        print(f"\n👋 Goodbye from {self.name}! Have a great day!\n")
        logger.info(f"{self.name} stopped. Total commands: {len(self.command_history)}")
    
    def __str__(self):
        return f"Nanobot(name='{self.name}', running={self.running})"