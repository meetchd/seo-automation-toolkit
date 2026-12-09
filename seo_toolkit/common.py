from urllib.parse import urlparse
import requests

def normalize_url(url: str) -> str:
    url = url.strip()
    if not url:
        raise ValueError("Please enter a website URL.")
    if "://" not in url:
        url = "https://" + url
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError("Enter a valid http:// or https:// URL.")
    return url

def fetch(url: str, user_agent: str = "SEOAutomationToolkit/1.0"):
    url = normalize_url(url)
    headers = {"User-Agent": user_agent}
    response = requests.get(url, headers=headers, timeout=20, allow_redirects=True)
    response.raise_for_status()
    return response
