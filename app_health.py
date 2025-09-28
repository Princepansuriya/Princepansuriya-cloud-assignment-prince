#!/usr/bin/env python3
"""
Application Health Checker Script
- Checks if an application (URL) is UP or DOWN
- Logs results in app_health.log
"""

import requests
import logging

# Configure logging
logging.basicConfig(filename="app_health.log",
                    level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")

# Replace this with your application URL
URL = "https://example.com"

def check_app_health(url):
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            logging.info(f"Application {url} is UP (Status: {response.status_code})")
            print(f"Application {url} is UP ✅")
        else:
            logging.warning(f"Application {url} is DOWN (Status: {response.status_code})")
            print(f"Application {url} is DOWN ❌ (Status: {response.status_code})")
    except requests.exceptions.RequestException as e:
        logging.error(f"Application {url} is DOWN - Error: {e}")
        print(f"Application {url} is DOWN ❌ - Error: {e}")

if __name__ == "__main__":
    check_app_health(URL)
