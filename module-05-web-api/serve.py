"""Run your API: python serve.py   Then open http://127.0.0.1:8000/docs"""
import importlib
import sys

import uvicorn

version = sys.argv[1] if len(sys.argv) > 1 else "starter.app"
uvicorn.run(importlib.import_module(version).create_app("splitit.db"), host="127.0.0.1", port=8000)
