from playwright.sync_api import sync_playwright

URL = "https://biblioteca-jesuslara-rbr.streamlit.app"

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto(URL, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(10000)

    body = page.inner_text("body")
    print("Page text (first 200 chars):", body[:200].replace("\n", " | "))

    wake = page.get_by_text("get this app back up", exact=False)
    if wake.count() > 0:
        wake.first.click()
        print("App was asleep: clicked the wake button")
        page.wait_for_timeout(40000)
    else:
        print("No wake button found")
        page.wait_for_timeout(20000)

    print("Final title:", page.title())
    browser.close()