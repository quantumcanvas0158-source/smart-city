import os
import subprocess
import sys
import time
from pathlib import Path
import shutil

def find_npm():
    npm = shutil.which("npm")
    if npm:
        return npm

    possible_paths = [
        r"C:\Program Files\nodejs\npm.cmd",
        r"C:\Program Files\nodejs\npm.exe",
        r"C:\Program Files (x86)\nodejs\npm.cmd",
        r"C:\Program Files (x86)\nodejs\npm.exe",
        str(Path.home() / "AppData/Roaming/npm/npm.cmd"),
        str(Path.home() / "AppData/Roaming/npm/npm.exe"),
    ]

    for p in possible_paths:
        if os.path.exists(p):
            return p

    print("❌ npm not found. Install Node.js from https://nodejs.org/")
    sys.exit(1)


NPM_CMD = find_npm()

BASE_DIR = Path(__file__).resolve().parent

BACKEND_DIR = BASE_DIR / "backend"
FRONTEND_DIR = BASE_DIR     # frontend is in the root folder
SERVER_JS = BACKEND_DIR / "server.js"


def run_backend():
    print("🚀 Starting backend server...")
    return subprocess.Popen(
        ["node", str(SERVER_JS)],
        cwd=str(BACKEND_DIR),
        shell=True
    )


def run_frontend():
    print("🌐 Starting frontend (Vite)...")
    return subprocess.Popen(
        [NPM_CMD, "run", "dev"],
        cwd=str(FRONTEND_DIR),   # root folder is frontend
        shell=True
    )


def main():
    print(f"BASE_DIR = {BASE_DIR}")
    print(f"BACKEND_DIR = {BACKEND_DIR}")
    print(f"FRONTEND_DIR = {FRONTEND_DIR}")
    print(f"SERVER_JS = {SERVER_JS}")

    print("=====================================")
    print("  SMART CITY — Python Launch Script  ")
    print("=====================================")

    backend = run_backend()
    time.sleep(2)

    frontend = run_frontend()

    print("✔ Everything started successfully.\n")
    print("🔔 Keep this terminal open!\n")

    try:
        backend.wait()
        frontend.wait()
    except KeyboardInterrupt:
        backend.terminate()
        frontend.terminate()
        print("\nShutdown complete.")


if __name__ == "__main__":
    main()
