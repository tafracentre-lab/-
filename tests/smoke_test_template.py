import asyncio
from playwright.async_api import async_playwright

async def run_smoke_test(url):
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(viewport={'width': 1280, 'height': 720})
        page = await context.new_page()

        print(f"Starting smoke test for: {url}")

        try:
            # 1. Navigation
            await page.goto(url)
            await page.wait_for_load_state('networkidle')
            print(f"  [PASS] Successfully navigated to {url}")

            # 2. Check Title
            title = await page.title()
            print(f"  [INFO] Page Title: {title}")

            # 3. Check for Language Toggle (SRS Requirement)
            # This is a template, so we use selectors that SHOULD exist in the future
            lang_toggle = await page.query_selector('text=/English|EN|العربية|Ar/i')
            if lang_toggle:
                print("  [PASS] Language toggle found.")
            else:
                print("  [WARN] Language toggle not found (Required by SRS).")

            # 4. Check for Dark Mode Toggle (SRS Requirement)
            dark_toggle = await page.query_selector('[id*="theme"], [class*="theme"], [id*="dark"], button:has-text("Dark")')
            if dark_toggle:
                print("  [PASS] Dark mode toggle found.")
            else:
                print("  [WARN] Dark mode toggle not found (Required by SRS).")

            # 5. Check for Main Navigation
            nav = await page.query_selector('nav')
            if nav:
                print("  [PASS] Main navigation bar present.")
            else:
                print("  [FAIL] Main navigation bar missing.")

            # Take a screenshot for the report
            await page.screenshot(path='tests/smoke_test_result.png')
            print("  [INFO] Screenshot saved to tests/smoke_test_result.png")

        except Exception as e:
            print(f"  [ERROR] Smoke test failed: {e}")
        finally:
            await browser.close()

if __name__ == "__main__":
    # Example usage: python3 tests/smoke_test_template.py https://tafra.tafra-eg.org/
    import sys
    target_url = sys.argv[1] if len(sys.argv) > 1 else 'https://tafra.tafra-eg.org/'
    asyncio.run(run_smoke_test(target_url))
