from urllib.parse import urlparse, urljoin, urlunparse


def normalize_url(url):
    parsed = urlparse(url)
    return urlunparse((parsed.scheme, parsed.netloc, parsed.path, "", "", ""))


def get_site_scope(root_url):
    parsed = urlparse(root_url)
    segments = [seg for seg in parsed.path.split("/") if seg]
    prefix = f"/{segments[0]}" if segments else "/"
    return parsed.scheme, parsed.netloc, prefix


def is_same_site(url, scheme, netloc, prefix):
    parsed = urlparse(url)
    if parsed.scheme and parsed.scheme != scheme:
        return False
    if parsed.netloc and parsed.netloc != netloc:
        return False
    return parsed.path.startswith(prefix)


def extract_internal_links(page_url, links, scheme, netloc, prefix):
    internal = set()
    for link in links:
        if not link:
            continue
        absolute = normalize_url(urljoin(page_url, link))
        if is_same_site(absolute, scheme, netloc, prefix):
            internal.add(absolute)
    return internal


def extract_drive_file_id(url):
    if "id=" in url:
        return url.split("id=")[-1].split("&")[0]
    if "/d/" in url:
        return url.split("/d/")[-1].split("/")[0]
    return None

