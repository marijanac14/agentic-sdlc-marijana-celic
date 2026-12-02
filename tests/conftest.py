import os
import sys

# Make the mars_rover package under src/ importable in tests (local and Docker).
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
