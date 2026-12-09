from collections import Counter
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup
from .common import fetch, normalize_url

def run_audit(url, user_agent="SEOAutomationToolkit/1.0"):
    start_url = normalize_url(url)
    response = fetch(start_url, user_agent)
    soup = BeautifulSoup(response.text, "html.parser")
    final_url = response.url
    title = soup.title.get_text(" ", strip=True) if soup.title else ""
    description_tag = soup.find("meta", attrs={"name": lambda x: x and x.lower() == "description"})
    description = description_tag.get("content", "").strip() if description_tag else ""
    canonical_tag = soup.find("link", rel=lambda x: x and "canonical" in x)
    canonical = canonical_tag.get("href", "").strip() if canonical_tag else ""
    h1s = [x.get_text(" ", strip=True) for x in soup.find_all("h1")]
    headings = {f"H{i}": len(soup.find_all(f"h{i}")) for i in range(1, 7)}
    images = soup.find_all("img")
    missing_alt = [img.get("src", "") for img in images if not img.has_attr("alt") or not img.get("alt", "").strip()]
    json_ld = soup.find_all("script", attrs={"type": "application/ld+json"})
    viewport = soup.find("meta", attrs={"name": lambda x: x and x.lower() == "viewport"})
    robots_meta = soup.find("meta", attrs={"name": lambda x: x and x.lower() == "robots"})
    links = []
    base_host = urlparse(final_url).netloc.lower()
    for a in soup.find_all("a", href=True):
        href = urljoin(final_url, a["href"].strip())
        p = urlparse(href)
        if p.scheme in ("http", "https"):
            links.append({
                "url": href,
                "type": "Internal" if p.netloc.lower() == base_host else "External",
                "anchor_text": a.get_text(" ", strip=True)[:120],
                "nofollow": "nofollow" in (a.get("rel") or [])
            })
    checks = []
    def add(name, passed, detail):
        checks.append({"Check": name, "Status": "PASS" if passed else "REVIEW", "Details": detail})
    add("HTTP response", response.status_code == 200, f"HTTP {response.status_code}; final URL: {final_url}")
    add("Page title", bool(title), title or "No title tag found")
    add("Title length", 30 <= len(title) <= 60, f"{len(title)} characters (rough guideline: 30–60)")
    add("Meta description", bool(description), description or "No meta description found")
    add("Meta description length", 70 <= len(description) <= 160, f"{len(description)} characters (rough guideline: 70–160)")
    add("H1 heading", len(h1s) == 1, f"{len(h1s)} H1 tag(s): {' | '.join(h1s) if h1s else 'None'}")
    add("Canonical URL", bool(canonical), canonical or "No canonical link found")
    add("Viewport meta", viewport is not None, "Viewport tag found" if viewport else "Viewport meta tag missing")
    add("Images have alt text", not missing_alt, f"{len(missing_alt)} image(s) missing alt text out of {len(images)}")
    add("Structured data", bool(json_ld), f"{len(json_ld)} JSON-LD block(s) found")
    add("Robots meta", True, robots_meta.get("content", "") if robots_meta else "No robots meta tag (usually fine)")
    add("Heading hierarchy", headings["H1"] >= 1, ", ".join(f"{k}: {v}" for k, v in headings.items()))
    add("Internal links", any(x["type"] == "Internal" for x in links), f"{sum(x['type']=='Internal' for x in links)} internal link(s) found")
    passed = sum(1 for x in checks if x["Status"] == "PASS")
    return {"checks": checks, "links": links, "passed": passed, "total": len(checks)}
