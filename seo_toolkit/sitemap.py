import xml.etree.ElementTree as ET
from .common import fetch

def check_sitemap(url, user_agent="SEOAutomationToolkit/1.0"):
    response = fetch(url, user_agent)
    try:
        root = ET.fromstring(response.content)
    except ET.ParseError as exc:
        raise ValueError(f"Could not parse XML: {exc}")
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    results = []
    # Supports both URL sets and sitemap indexes.
    for node in root.findall(".//sm:url", ns):
        loc = node.findtext("sm:loc", default="", namespaces=ns)
        lastmod = node.findtext("sm:lastmod", default="", namespaces=ns)
        if loc:
            results.append({"URL": loc, "Last modified": lastmod})
    if not results:
        for node in root.findall(".//sm:sitemap", ns):
            loc = node.findtext("sm:loc", default="", namespaces=ns)
            lastmod = node.findtext("sm:lastmod", default="", namespaces=ns)
            if loc:
                results.append({"Sitemap": loc, "Last modified": lastmod})
    if not results:
        raise ValueError("No <loc> entries found. Check whether this is a valid sitemap XML.")
    return results
