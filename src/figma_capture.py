"""Capture Quantexa Brand Portal from Figma prototype."""

from playwright.sync_api import sync_playwright
from pathlib import Path

OUTPUT_DIR = Path(__file__).parent.parent / "output"
FIGMA_URL = "https://www.figma.com/proto/akdlWl3yQ5B0UqoNJBlJIv/Quantexa-Brand-Portal?node-id=4-2630&scaling=min-zoom&content-scaling=fixed"


def capture_figma_brand_portal():
    """Capture the Figma brand portal prototype."""
    OUTPUT_DIR.mkdir(exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1920, "height": 1080})
        page = context.new_page()

        print(f"Loading Figma prototype: {FIGMA_URL}")
        page.goto(FIGMA_URL, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(2000)

        # Accept cookies if dialog appears
        try:
            allow_cookies = page.get_by_text("Allow all cookies")
            if allow_cookies.is_visible():
                allow_cookies.click()
                print("Accepted cookies")
                page.wait_for_timeout(2000)
        except Exception:
            pass

        # Wait for prototype content to load
        page.wait_for_timeout(3000)

        # Screenshot the view
        page.screenshot(path=OUTPUT_DIR / "figma_brand_portal_1.png")
        print("Captured main view")

        # Extract visible text
        text_content = page.evaluate("""
            () => document.body.innerText
        """)

        # Try clicking on the prototype to navigate
        # Click in the center area where content likely is
        page.mouse.click(960, 540)
        page.wait_for_timeout(1500)
        page.screenshot(path=OUTPUT_DIR / "figma_brand_portal_2.png")

        # Try arrow keys to navigate slides
        for i in range(5):
            page.keyboard.press("ArrowRight")
            page.wait_for_timeout(1000)
            page.screenshot(path=OUTPUT_DIR / f"figma_brand_portal_nav_{i+1}.png")
            print(f"Captured navigation step {i+1}")

        # Get final text content
        final_text = page.evaluate("() => document.body.innerText")

        browser.close()
        return text_content, final_text


if __name__ == "__main__":
    initial, final = capture_figma_brand_portal()

    with open(OUTPUT_DIR / "figma_content.txt", "w") as f:
        f.write("=== INITIAL ===\n")
        f.write(initial)
        f.write("\n\n=== AFTER NAVIGATION ===\n")
        f.write(final)

    print("\nDone - check output/ folder for screenshots")
