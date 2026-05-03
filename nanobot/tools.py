"""ToolExecutor - Pattern matching and tool execution"""
import re
from typing import Tuple, List, Optional

class ToolExecutor:
    """Execute tools with pattern priority (Allow > Deny)"""
    
    def __init__(self):
        # Allow patterns - HIGHEST PRIORITY
        self.allow_patterns = [
            r"^(?i)(run|execute)\s+.*",      # run anything, execute anything
            r"^(?i)echo\s+.*",                # echo commands
            r"^(?i)status",                   # status check
            r"^(?i)help",                     # help command
            r"^(?i)(hello|hi|hey)",           # greetings
            r"^(?i)time",                     # time check
            r"^(?i)date",                     # date check
            r"^(?i)test\s+.*",                # test commands
            r"^(?i)build\s+.*",               # build commands
            r"^(?i)deploy\s+.*",              # deploy commands
        ]
        
        # Deny patterns - LOWER PRIORITY (only if no allow pattern matches)
        self.deny_patterns = [
            r"(?i).*(rm|delete|remove)\s+(-rf?|--force).*",  # dangerous deletes
            r"(?i).*sudo\s+.*",                               # sudo commands
            r"(?i).*format\s+.*",                             # format commands
            r"(?i).*drop\s+(database|table).*",               # SQL drops
            r"(?i).*shutdown\s+.*",                           # shutdown
            r"(?i).*reboot\s+.*",                             # reboot
            r"(?i).*mkfs\s+.*",                               # make filesystem
            r"(?i).*dd\s+.*",                                 # dd command
            r"(?i).*>+\s*/dev/.*",                            # write to devices
            r"(?i).*chmod\s+777\s+.*",                        # unsafe permissions
        ]
        
        # Allowed commands list
        self.allowed_commands = []
    
    def check_allowed_patterns(self, text: str) -> Tuple[bool, Optional[str]]:
        """
        Check if text matches any allow pattern.
        Returns: (is_allowed, matched_pattern)
        """
        for pattern in self.allow_patterns:
            if re.match(pattern, text, re.IGNORECASE):
                return True, pattern
        return False, None
    
    def check_deny_patterns(self, text: str) -> Tuple[bool, Optional[str]]:
        """
        Check if text matches any deny pattern.
        Returns: (is_denied, matched_pattern)
        """
        for pattern in self.deny_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                return True, pattern
        return False, None
    
    def execute(self, command: str) -> str:
        """Execute allowed commands"""
        if not command:
            return "Nothing to execute"
        
        # Check security first
        allowed, _ = self.check_allowed_patterns(command)
        if not allowed:
            denied, pattern = self.check_deny_patterns(command)
            if denied:
                return f"🔒 Security: Command denied (matched: {pattern})"
            return f"❌ Command not allowed: {command}"
        
        # Execute based on command type
        cmd_lower = command.lower()
        
        if cmd_lower.startswith('test'):
            return f"🧪 Running tests for: {command[4:].strip()}"
        elif cmd_lower.startswith('build'):
            return f"🏗️ Building: {command[5:].strip()}"
        elif cmd_lower.startswith('deploy'):
            return f"🚀 Deploying: {command[6:].strip()}"
        else:
            return f"⚙️ Executing: {command}"
    
    def add_allow_pattern(self, pattern: str):
        """Add custom allow pattern"""
        self.allow_patterns.append(pattern)
        return f"✅ Added allow pattern: {pattern}"
    
    def add_deny_pattern(self, pattern: str):
        """Add custom deny pattern"""
        self.deny_patterns.append(pattern)
        return f"⚠️ Added deny pattern: {pattern}"
    
    def list_patterns(self) -> dict:
        """List all patterns"""
        return {
            "allow_patterns": self.allow_patterns,
            "deny_patterns": self.deny_patterns
        }