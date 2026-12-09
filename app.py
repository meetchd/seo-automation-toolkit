import streamlit as st
import pandas as pd
from seo_toolkit.audit import run_audit
from seo_toolkit.sitemap import check_sitemap
from seo_toolkit.robots import check_robots

st.set_page_config(page_title="SEO Automation Toolkit", page_icon="🔎", layout="wide")
st.title("🔎 SEO Automation Toolkit")
st.caption("A practical starter toolkit for on-page and technical SEO checks.")

with st.sidebar:
    st.header("Website")
    url = st.text_input("Website URL", placeholder="https://example.com")
    user_agent = st.text_input("User-Agent", value="JaseirSEOAuditBot/1.0")
    st.caption("Only audit websites you own or are authorized to test.")

tab1, tab2, tab3 = st.tabs(["Website audit", "XML sitemap", "robots.txt"])

with tab1:
    st.subheader("On-page SEO audit")
    if st.button("Run website audit", type="primary", disabled=not url.strip()):
        with st.spinner("Fetching page and checking SEO signals..."):
            try:
                result = run_audit(url, user_agent)
                st.metric("SEO checks passed", f'{result["passed"]}/{result["total"]}')
                st.progress(result["passed"] / max(result["total"], 1))
                st.dataframe(pd.DataFrame(result["checks"]), use_container_width=True, hide_index=True)
                if result["links"]:
                    st.subheader("Links found")
                    st.dataframe(pd.DataFrame(result["links"]), use_container_width=True, hide_index=True)
                st.download_button(
                    "Download audit CSV",
                    pd.DataFrame(result["checks"]).to_csv(index=False).encode("utf-8"),
                    file_name="seo-audit.csv",
                    mime="text/csv",
                )
            except Exception as exc:
                st.error(str(exc))

with tab2:
    st.subheader("XML sitemap checker")
    sitemap_url = st.text_input("Sitemap URL", value=(url.rstrip("/") + "/sitemap.xml") if url.strip() else "")
    if st.button("Check sitemap", disabled=not sitemap_url.strip()):
        try:
            result = check_sitemap(sitemap_url, user_agent)
            st.success(f'Found {len(result)} URL(s).')
            st.dataframe(pd.DataFrame(result), use_container_width=True, hide_index=True)
            st.download_button("Download sitemap URLs", pd.DataFrame(result).to_csv(index=False).encode(), "sitemap-urls.csv", "text/csv")
        except Exception as exc:
            st.error(str(exc))

with tab3:
    st.subheader("robots.txt checker")
    robots_url = st.text_input("robots.txt URL", value=(url.rstrip("/") + "/robots.txt") if url.strip() else "")
    if st.button("Fetch robots.txt", disabled=not robots_url.strip()):
        try:
            status, body = check_robots(robots_url, user_agent)
            st.write(f"HTTP status: **{status}**")
            st.code(body or "(Empty response)", language="text")
        except Exception as exc:
            st.error(str(exc))

st.divider()
st.caption("This tool provides automated indicators, not a guarantee of Google rankings. Verify important findings manually.")
