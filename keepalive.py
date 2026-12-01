from playwright.sync_api import sync_playwright

URL = "https://bibliteca-jesuslara-rbr.streamlit.app"

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto(URL, wait_until="domcontentloaded", timeout=60000)
    try:
        page.get_by_role("button", name="Yes, get this app back up!").click(timeout=15000)
        print("App was asleep: woke it up")
    except Exception:
        print("App already awake")
    page.wait_for_timeout(30000)   # let the app load and the websocket connect
    browser.close()