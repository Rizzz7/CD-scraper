import asyncio

from playwright.async_api import async_playwright

from core.logging import log_info
from core.url_utils import get_site_scope, normalize_url, extract_internal_links
from core.metadata import get_prof_and_subject


async def auto_scroll(page, max_rounds=10, pause_ms=800):
    last_height = 0
    for _ in range(max_rounds):
        height = await page.evaluate("() => document.body.scrollHeight")
        if height == last_height:
            break
        last_height = height
        await page.evaluate("() => window.scrollTo(0, document.body.scrollHeight)")
        await page.wait_for_timeout(pause_ms)


async def scrape_page(browser, url):
    page = await browser.new_page()

    try:
        log_info(f"Opening {url}")
        await page.goto(url)
        await page.wait_for_load_state("networkidle")
        await auto_scroll(page)

        links = await page.eval_on_selector_all(
            "a",
            "elements => elements.map(el => el.href)"
        )

        extra_links = await page.eval_on_selector_all(
            "iframe, [data-url]",
            "elements => elements.map(el => el.src || el.dataset.url || '')"
        )

        return [link for link in links + extra_links if link]
    finally:
        await page.close()


def extract_useful_links(links):
    return [
        link for link in links
        if any(x in link for x in [".pdf", ".doc", ".ppt", "drive.google.com"])
    ]


def build_link_records(url, links):
    prof_name, subject = get_prof_and_subject(url)
    return [
        {"professor": prof_name, "subject": subject, "link": link}
        for link in links
    ]


def dedupe_by_link(items):
    seen = set()
    unique = []
    for item in items:
        if item["link"] in seen:
            continue
        seen.add(item["link"])
        unique.append(item)
    return unique


async def crawl_site_urls(urls):
    all_links = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        try:
            for root_url in urls:
                scheme, netloc, prefix = get_site_scope(root_url)
                to_visit = [normalize_url(root_url)]
                visited = set()

                while to_visit:
                    current_url = to_visit.pop()
                    if current_url in visited:
                        continue
                    visited.add(current_url)

                    links = await scrape_page(browser, current_url)
                    await asyncio.sleep(1)

                    useful_links = extract_useful_links(links)
                    all_links.extend(build_link_records(root_url, useful_links))

                    internal_links = extract_internal_links(current_url, links, scheme, netloc, prefix)
                    for internal in internal_links:
                        if internal not in visited:
                            to_visit.append(internal)
        finally:
            await browser.close()

    return dedupe_by_link(all_links)

