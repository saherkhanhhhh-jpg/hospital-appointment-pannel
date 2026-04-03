"""
Start the hospital appointment server from the workspace root.

From this folder run:

    python run.py

This runs the real app in hospital-appointment-pannel-main/ so imports and Flask's
debug reloader work correctly.
"""
import os
import subprocess
import sys

if __name__ == "__main__":
    _root = os.path.dirname(os.path.abspath(__file__))
    _inner_dir = os.path.join(_root, "hospital-appointment-pannel-main")
    _inner_app = os.path.join(_inner_dir, "app.py")
    if not os.path.isfile(_inner_app):
        raise SystemExit(
            "Could not find app.py at:\n  " + _inner_app + "\n"
            "Open the correct project folder and try again."
        )
    raise SystemExit(subprocess.call([sys.executable, _inner_app], cwd=_inner_dir))
