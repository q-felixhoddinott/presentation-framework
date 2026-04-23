"""Capture corporate branding from quantexa.com using Playwright."""

from playwright.sync_api import sync_playwright
from pathlib import Path

OUTPUT_DIR = Path(__file__).parent.parent / "output"


def capture_quantexa_branding():
    """Capture branding elements from quantexa.com."""
    OUTPUT_DIR.mkdir(exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1920, "height": 1080})

        # Visit main site
        page.goto("https://www.quantexa.com", wait_until="networkidle")
        page.screenshot(path=OUTPUT_DIR / "quantexa_homepage.png", full_page=False)

        # Extract branding info
        branding = {}

        # Get logo
        logo = page.query_selector('img[alt*="Quantexa"], img[src*="logo"], .logo img, header img')
        if logo:
            logo_src = logo.get_attribute("src")
            branding["logo_url"] = logo_src
            print(f"Logo found: {logo_src}")

        # Extract colors from CSS
        colors = page.evaluate("""
            () => {
                const styles = getComputedStyle(document.body);
                const colors = new Set();
                document.querySelectorAll('*').forEach(el => {
                    const style = getComputedStyle(el);
                    ['backgroundColor', 'color', 'borderColor'].forEach(prop => {
                        const val = style[prop];
                        if (val && val !== 'rgba(0, 0, 0, 0)' && val !== 'transparent') {
                            colors.add(val);
                        }
                    });
                });
                return Array.from(colors).slice(0, 20);
            }
        """)
        branding["sample_colors"] = colors
        print(f"Sample colors: {colors[:10]}")

        # Check for brand/style guide links
        brand_links = page.evaluate("""
            () => {
                const links = Array.from(document.querySelectorAll('a'));
                return links
                    .filter(a => /brand|style|press|media|asset/i.test(a.textContent + a.href))
                    .map(a => ({text: a.textContent.trim(), href: a.href}))
                    .slice(0, 10);
            }
        """)
        branding["brand_links"] = brand_links
        print(f"Brand-related links: {brand_links}")

        # Look for footer/about sections
        page.screenshot(path=OUTPUT_DIR / "quantexa_full.png", full_page=True)

        browser.close()
        return branding


if __name__ == "__main__":
    result = capture_quantexa_branding()
    print("\n=== Branding Summary ===")
    for key, value in result.items():
        print(f"{key}: {value}")
