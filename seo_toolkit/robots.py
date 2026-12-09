from .common import fetch

def check_robots(url, user_agent="SEOAutomationToolkit/1.0"):
    response = fetch(url, user_agent)
    return response.status_code, response.text
