"""Navigate to Color section in Quantexa Brand Portal."""

from playwright.sync_api import sync_playwright
from pathlib import Path

OUTPUT_DIR = Path(__file__).parent.parent / "output"
FIGMA_URL = "https://www.figma.com/proto/akdlWl3yQ5B0UqoNJBlJIv/Quantexa-Brand-Portal?node-id=4-2630&scaling=min-zoom&content-scaling=fixed"


def capture_brand_sections():
    """Capture different brand sections."""
    OUTPUT_DIR.mkdir(exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1920, "height": 1080})

        page.goto(FIGMA_URL, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(2000)

        # Accept cookies
        try:
            page.get_by_text("Allow all cookies").click()
            page.wait_for_timeout(2000)
        except Exception:
            pass

        sections = ["Color", "Fonts", "Gradients"]

        for section in sections:
            try:
                link = page.get_by_text(section, exact=True).first
                if link.is_visible():
                    link.click()
                    page.wait_for_timeout(2000)
                    page.screenshot(path=OUTPUT_DIR / f"figma_{section.lower()}.png")
                    print(f"Captured {section} section")

                    # Scroll down to see more
                    page.evaluate("window.scrollTo(0, 500)")
                    page.wait_for_timeout(500)
                    page.screenshot(path=OUTPUT_DIR / f"figma_{section.lower()}_2.png")
            except Exception as e:
                print(f"Could not capture {section}: {e}")

        browser.close()


if __name__ == "__main__":
    capture_brand_sections()
    print("\nDone - check output/ folder")
