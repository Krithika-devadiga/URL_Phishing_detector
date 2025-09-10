import re

def check_url(url):
    reasons = []

    # Ensure URL has a protocol
    if not url.startswith(("http://", "https://")):
        url = "http://" + url   # Default to http for checking

    # Rule 1: Check if HTTP instead of HTTPS
    if url.startswith("http://"):
        reasons.append("Not using HTTPS")

    # Rule 2: Presence of '@' symbol
    if "@" in url:
        reasons.append("Contains '@' symbol (possible redirection)")

    # Rule 3: Too many subdomains
    if url.count('.') > 3:
        reasons.append("Too many subdomains")

    # Rule 4: Suspicious keywords
    suspicious_keywords = ["login", "verify", "update", "free", "bonus", "bank", "secure"]
    for keyword in suspicious_keywords:
        if keyword in url.lower():
            reasons.append(f"Contains keyword '{keyword}'")

    # Rule 5: Very long URL
    if len(url) > 75:
        reasons.append("URL too long")

    return url, reasons


if __name__ == "__main__":
    user_input = input("Enter URL(s): ")

    # Allow multiple URLs separated by space
    urls = user_input.split()

    for url in urls:
        checked_url, reasons = check_url(url)
        if reasons:
            print(f"\n[SUSPICIOUS] {checked_url}")
            print("  Reasons:")
            for r in reasons:
                print(f"   - {r}")
        else:
            print(f"\n[SAFE] {checked_url}")
