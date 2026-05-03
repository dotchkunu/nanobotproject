"""Unit tests for Nanobot core functionality"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from nanobot.core import Nanobot
from nanobot.tools import ToolExecutor
from nanobot.utils import helper, sanitize_input

class TestNanobot:
    """Test cases for Nanobot class"""
    
    def test_initialization(self):
        """Test bot initialization"""
        bot = Nanobot("TestBot")
        assert bot.name == "TestBot"
        assert bot.running == False
        assert bot.command_history == []
    
    def test_process_input_allowed(self):
        """Test allowed commands processing"""
        bot = Nanobot("TestBot")
        result = bot.process_input("echo hello")
        assert "Echo: hello" in result or "Executed" in result
    
    def test_echo_command(self):
        """Test echo functionality"""
        bot = Nanobot("TestBot")
        result = bot.execute_command("echo test message")
        assert "test message" in result
    
    def test_status_command(self):
        """Test status command"""
        bot = Nanobot("TestBot")
        result = bot.execute_command("status")
        assert "running" in result.lower()
    
    def test_greeting(self):
        """Test greeting response"""
        bot = Nanobot("TestBot")
        result = bot.execute_command("hello")
        assert "hello" in result.lower() or "hi" in result.lower()

class TestToolExecutor:
    """Test cases for ToolExecutor class"""
    
    def test_allow_patterns_priority(self):
        """Test that allow patterns have priority"""
        executor = ToolExecutor()
        
        # Should be allowed (allow pattern matches)
        allowed, pattern = executor.check_allowed_patterns("run test")
        assert allowed == True
    
    def test_deny_patterns(self):
        """Test deny patterns work"""
        executor = ToolExecutor()
        
        # Should be denied (deny pattern matches)
        denied, pattern = executor.check_deny_patterns("rm -rf /")
        assert denied == True
    
    def test_execute_allowed(self):
        """Test execution of allowed commands"""
        executor = ToolExecutor()
        result = executor.execute("run test command")
        assert "Executing" in result or "test" in result

class TestUtils:
    """Test cases for utilities"""
    
    def test_helper(self):
        """Test helper function"""
        result = helper()
        assert "Utility" in result
    
    def test_sanitize_input(self):
        """Test input sanitization"""
        dangerous = "rm -rf /; echo test"
        sanitized = sanitize_input(dangerous)
        assert ";" not in sanitized

if __name__ == "__main__":
    pytest.main([__file__, "-v"])