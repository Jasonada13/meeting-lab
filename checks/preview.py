from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
file = root / "index.html"
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(
        viewport={"width": 1340, "height": 890}, device_scale_factor=1
    )
    page.set_default_timeout(2200)
    errors = []
    requests = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on(
        "request",
        lambda r: requests.append(r.url) if r.url.startswith("http") else None,
    )
    page.goto(file.as_uri())
    assert page.locator("#questions button").count() == 10
    assert "Monday" in page.inner_text("#sources")
    assert "Friday" in page.inner_text("#sources")
    assert not page.locator("#answerKey").is_visible()
    assert not page.locator("#run").is_enabled()
    page.screenshot(path=str(root / "checks" / "preview.png"), full_page=True)
    page.locator("summary").first.click()
    assert "Monday" in page.inner_text("#answerKey")
    for ix, fact in enumerate(
        [
            "Monday",
            "Priya Shah",
            "18,400",
            "East Quay",
            "48 hours",
            "unapproved",
            "28 May",
            "12 units",
            "not announced",
            "",
        ]
    ):
        page.locator("#questions button").nth(ix).click()
        assert fact.lower() in page.inner_text("#sources").lower(), (
            ix,
            page.inner_text("#sources"),
        )
        assert "WRONG PROJECT" not in page.inner_text("#sources")
    assert "No matching" in page.inner_text("#sources")
    page.fill("#ask", "Who is responsible for the revised drawings?")
    page.press("#ask", "Enter")
    assert "Priya Shah" in page.inner_text("#sources")
    for question, latest in [
        ("Is Friday still correct for the supplier meeting?", "H12"),
        ("Did we get the full £22,000?", "H10"),
        ("Should I drive to West Quay?", "H13"),
    ]:
        page.fill("#ask", question)
        page.press("#ask", "Enter")
        assert page.locator("#sources strong").first.inner_text() == latest, (
            question,
            page.inner_text("#sources"),
        )
    page.fill("#ask", "<script>alert(1)</script> lunar rover")
    page.press("#ask", "Enter")
    assert "No matching" in page.inner_text("#sources")
    page.locator("#questions button").first.click()
    page.set_viewport_size({"width": 390, "height": 844})
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    page.screenshot(path=str(root / "checks" / "phone.png"), full_page=True)
    assert not requests and not errors, (requests, errors)
    print(
        "10 questions, custom search, unknowns, project isolation, mobile width and zero HTTP requests verified"
    )
    browser.close()
