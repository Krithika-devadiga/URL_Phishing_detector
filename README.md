# URL Phishing Detector 🔒

A simple Python command-line tool that detects potentially malicious URLs.

## Features
- Detects `@` symbol redirection
- Checks for HTTPS vs HTTP
- Flags suspicious keywords (login, bank, verify, etc.)
- Warns for too many subdomains
- Identifies very long URLs

## Tech Stack
- Python 3 (Regex, String Handling)

## Usage
```bash
python phishing_detector.py
