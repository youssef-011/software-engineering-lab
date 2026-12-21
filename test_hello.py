import subprocess
import sys
import unittest
from pathlib import Path


class HelloScriptTest(unittest.TestCase):
    def test_prints_greeting(self):
        script = Path(__file__).with_name("hello.py")
        result = subprocess.run(
            [sys.executable, script], check=True, capture_output=True, text=True
        )
        self.assertEqual(result.stdout, "Hello Zenhome\n")
