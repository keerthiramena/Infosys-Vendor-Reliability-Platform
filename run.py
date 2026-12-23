"""
Vendor Reliability Intelligence Platform - Unified Launcher Script
Runs both the FastAPI backend and the Angular frontend with a single command.
Usage: python run.py
"""

import os
import sys
import subprocess
import threading
import time
import webbrowser

# Ensure UTF-8 console output where supported
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

def find_python_executable():
    """Locate the best python interpreter (preferring .venv/venv)."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(base_dir, ".venv", "Scripts", "python.exe"),
        os.path.join(base_dir, "venv", "Scripts", "python.exe"),
        os.path.join(base_dir, ".venv", "bin", "python"),
        os.path.join(base_dir, "venv", "bin", "python"),
        sys.executable,
    ]
    for candidate in candidates:
        if os.path.exists(candidate):
            return candidate
    return sys.executable

def find_npm_executable():
    """Locate npm command."""
    if sys.platform == "win32":
        return "npm.cmd"
    return "npm"

def stream_output(process, prefix):
    """Stream process stdout/stderr cleanly."""
    try:
        for line in iter(process.stdout.readline, ""):
            if not line:
                break
            print(f"{prefix} {line.rstrip()}")
    except Exception:
        pass

def open_browser_tab():
    """Open browser to the Angular UI once servers are ready."""
    time.sleep(5)
    print("\n" + "=" * 70)
    print("  >> OPENING APPLICATION IN BROWSER: http://localhost:4200")
    print("  >> Login Email:    admin@vendor.com")
    print("  >> Login Password: Admin@123456 (or admin123)")
    print("=" * 70 + "\n")
    try:
        webbrowser.open("http://localhost:4200")
    except Exception:
        pass

def main():
    root_dir = os.path.dirname(os.path.abspath(__file__))
    frontend_dir = os.path.join(root_dir, "frontend")
    python_exe = find_python_executable()
    npm_cmd = find_npm_executable()

    print("=" * 70)
    print("  VENDOR RELIABILITY INTELLIGENCE PLATFORM (VRIP)")
    print("=" * 70)
    print(f"  * Root Directory:     {root_dir}")
    print(f"  * Python Executable:  {python_exe}")
    print(f"  * Backend Endpoint:   http://127.0.0.1:8000 (API Docs: http://127.0.0.1:8000/docs)")
    print(f"  * Frontend Web App:   http://localhost:4200")
    print("=" * 70)
    print("Starting services... KEEP THIS WINDOW OPEN during your demo.\n")

    backend_cmd = [
        python_exe,
        "-m",
        "uvicorn",
        "app.main:app",
        "--host",
        "127.0.0.1",
        "--port",
        "8000",
        "--reload",
        "--reload-dir",
        "app",
    ]

    frontend_cmd = [npm_cmd, "start"]

    processes = []

    try:
        # 1. Start Backend
        backend_proc = subprocess.Popen(
            backend_cmd,
            cwd=root_dir,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            encoding="utf-8",
            errors="replace"
        )
        processes.append(("Backend", backend_proc))

        # 2. Start Frontend
        frontend_proc = subprocess.Popen(
            frontend_cmd,
            cwd=frontend_dir,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            encoding="utf-8",
            errors="replace",
            shell=(sys.platform == "win32")
        )
        processes.append(("Frontend", frontend_proc))

        # 3. Stream logs
        t_backend = threading.Thread(
            target=stream_output,
            args=(backend_proc, "[BACKEND]"),
            daemon=True
        )
        t_frontend = threading.Thread(
            target=stream_output,
            args=(frontend_proc, "[FRONTEND]"),
            daemon=True
        )
        t_backend.start()
        t_frontend.start()

        # 4. Open browser
        threading.Thread(target=open_browser_tab, daemon=True).start()

        # 5. Keep alive
        while True:
            time.sleep(1)
            # Check if any exited unexpectedly
            for name, proc in processes:
                if proc.poll() is not None:
                    print(f"\n[!] {name} stopped unexpectedly (exit code {proc.returncode}).")
                    return

    except KeyboardInterrupt:
        print("\nStopping all services...")
    finally:
        for name, proc in processes:
            if proc.poll() is None:
                if sys.platform == "win32":
                    subprocess.call(["taskkill", "/F", "/T", "/PID", str(proc.pid)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                else:
                    proc.terminate()
        print("Services stopped.")

if __name__ == "__main__":
    main()
