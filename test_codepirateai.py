# test_codepirateai.py
"""
Tests for CodePirateAI module.
"""

import unittest
from codepirateai import CodePirateAI

class TestCodePirateAI(unittest.TestCase):
    """Test cases for CodePirateAI class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CodePirateAI()
        self.assertIsInstance(instance, CodePirateAI)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CodePirateAI()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
