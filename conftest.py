"""
Pytest configuration file
"""

import sys
from pathlib import Path

# Add parent directory to path to allow imports without installation
root_dir = Path(__file__).parent
sys.path.insert(0, str(root_dir))
