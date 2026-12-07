# test_miniutils.py
"""
Tests for mini-utils module.
"""

import unittest
from miniutils import mini-utils

class Testmini-utils(unittest.TestCase):
    """Test cases for mini-utils class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = mini-utils()
        self.assertIsInstance(instance, mini-utils)
        
    def test_run_method(self):
        """Test the run method."""
        instance = mini-utils()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
