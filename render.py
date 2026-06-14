#!/usr/bin/env python
"""Render concept.html to a print-quality PDF using Playwright/Chromium."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).parent
HTML = (HERE / "concept.html").resolve()
OUT = (HERE / "Finn_and_Juice_Concept_and_Vision.pdf").resolve()


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(HTML.as_uri(), wait_until="networkidle")
        # Ensure all web fonts are fully loaded before printing
        try:
            page.evaluate("async () => { await document.fonts.ready; }")
        except Exception:
            pass
        loaded = page.evaluate(
            "() => Array.from(document.fonts).filter(f => f.status==='loaded').map(f => f.family + ' ' + f.weight)"
        )
        print("Loaded fonts:", sorted(set(loaded)))
        page.wait_for_timeout(800)
        page.pdf(
            path=str(OUT),
            width="210mm",
            height="297mm",
            print_background=True,
            margin={"top": "0", "bottom": "0", "left": "0", "right": "0"},
            prefer_css_page_size=True,
        )
        browser.close()
    print(f"PDF written to: {OUT}")


if __name__ == "__main__":
    main()
