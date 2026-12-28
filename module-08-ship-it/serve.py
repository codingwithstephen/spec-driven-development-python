"""Start SplitIt. Every setting comes from the environment, so no password is ever in the code."""
import importlib
import os
import sys

import uvicorn


def setting(name):
    return os.environ.get(name) or sys.exit(f"error: set {name} first")


if __name__ == "__main__":
    module = importlib.import_module(os.environ.get("SPLITIT_APP", "starter.app"))
    app = module.create_app(setting("SPLITIT_DATA"), setting("SPLITIT_PASSWORD"), os.environ.get("SPLITIT_VERSION", "dev"))
    uvicorn.run(app, host=os.environ.get("HOST", "127.0.0.1"), port=int(os.environ.get("PORT", "8000")))
