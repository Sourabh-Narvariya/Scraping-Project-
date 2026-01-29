"""
Main entry point for the Job Scraper application
Run this file to start the Streamlit web app
"""

import subprocess
import sys

if __name__ == "__main__":
    subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])
