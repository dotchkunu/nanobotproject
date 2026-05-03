"""Unit tests for Nanobot core functionality"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from nanobot.core import Nanobot
from nanobot.tools import ToolExecutor

class TestNanobot:
    def test_initialization(self):
        bot = Nanobot("TestBot")
        assert bot.name == "TestBot"
        print("✅ Initialization test passed!")
    
    def test_echo_command(self):
        bot = Nanobot("TestBot")
        result = bot.execute_command("echo test message")
        assert "test message" in result
        print("✅ Echo test passed!")

class TestToolExecutor:
    def test_allow_patterns(self):
        executor = ToolExecutor()
        allowed, pattern = executor.check_allowed_patterns("run test")
        assert allowed == True
        print("✅ Allow patterns test passed!")
    
    def test_deny_patterns(self):
        executor = ToolExecutor()
        denied, pattern = executor.check_deny_patterns("rm -rf /")
        assert denied == True
        print("✅ Deny patterns test passed!")

if __name__ == "__main__":
    print("\n" + "="*50)
    print("🧪 Running Nanobot Tests...")
    print("="*50 + "\n")
    
    TestNanobot().test_initialization()
    TestNanobot().test_echo_command()
    TestToolExecutor().test_allow_patterns()
    TestToolExecutor().test_deny_patterns()
    
    print("\n" + "="*50)
    print("🎉 All tests passed!")
    print("="*50)