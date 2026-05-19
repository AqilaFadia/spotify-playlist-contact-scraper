import subprocess
import sys
import time
from datetime import datetime


python_executable = sys.executable
INTERVAL_MINUTES = 15


def run_scraper():
    print(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Running main.py...")
    result = subprocess.run([python_executable, "main.py"])

    if result.returncode == 0:
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] main.py finished successfully.")
    else:
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] main.py failed with return code {result.returncode}.")


def main():
    try:
        while True:
            run_scraper()
            print(f"Waiting {INTERVAL_MINUTES} minutes...\n")
            time.sleep(INTERVAL_MINUTES * 60)
    except KeyboardInterrupt:
        print("\nScheduler stopped by user (Ctrl+C).")


if __name__ == "__main__":
    main()