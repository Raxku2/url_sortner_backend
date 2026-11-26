from urllib.parse import urlparse, urlunparse


def normalize_and_validate_url(url: str) -> str | None:
    """Adds http:// if missing using urllib and returns the valid URL, or None if invalid."""
    url = url.strip()
    if not url:
        return None

    # Parse initially; prepend '//' if no scheme is present so urllib
    # treats the domain as netloc instead of path
    parsed = urlparse(url if "://" in url else f"//{url}")

    # Default to 'http' if scheme is missing
    scheme = parsed.scheme.lower() or "http"

    # Allow only http or https
    if scheme not in ("http", "https"):
        return None

    # Reconstruct the clean URL with the scheme included
    return urlunparse(parsed._replace(scheme=scheme))
