#!/usr/bin/env python3
"""Check a URL before crawling it. Added by rqstudio.
Usage: python3 url_check.py https://example.com
"""
import sys, urllib.request
def main(url):
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "rqstudio-url-check"})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            print(url, r.status, r.headers.get_content_type())
    except Exception as e:
        print(url, "ERROR", e)
if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "https://example.com")
