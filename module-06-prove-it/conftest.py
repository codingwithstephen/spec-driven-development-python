import importlib.util
import os
import sys
from pathlib import Path

from hypothesis import settings

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT))

# The same inputs on every run, so a result can be repeated. Remove this to search somewhere new each time.
settings.register_profile("course", derandomize=True, database=None, max_examples=300, deadline=None)
settings.load_profile("course")

# break_it.py uses this to swap a planted bug in for the real code.
if version := os.environ.get("SPLITIT_UNDER_TEST"):
    import splitit
    spec = importlib.util.spec_from_file_location("splitit.core", version)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    sys.modules["splitit.core"] = splitit.core = module
