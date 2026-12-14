import json, sys, subprocess, urllib.request, urllib.error
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
folder = root
proc = subprocess.Popen(
    [sys.executable, "Start.py", "--no-browser"],
    cwd=folder,
    stdout=subprocess.PIPE,
    text=True,
)
try:
    url = proc.stdout.readline().strip()
    assert url.startswith("http://127.0.0.1:")
    for path in ("Start.py", "../index.html", "test.txt"):
        try:
            urllib.request.urlopen(url + path)
            raise AssertionError("served " + path)
        except urllib.error.HTTPError as err:
            assert err.code == 404
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page(viewport={"width": 1320, "height": 950})
        page.set_default_timeout(5000)
        errors = []
        requests = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("request", lambda r: requests.append(r.url))
        page.goto(url)
        page.locator("#run:enabled").wait_for()
        page.select_option("#model", "llama3.1:latest")
        assert "7%" not in page.inner_text("#sources")
        for rep in range(int(sys.argv[1]) if len(sys.argv) > 1 else 1):
            page.click("#run")
            page.locator("#save:visible").wait_for(timeout=180000)
            page.locator("#questions button").first.click()
            if rep == 0:
                page.screenshot(path=str(root / "checks" / "live.png"), full_page=True)
            with page.expect_download() as d:
                page.click("#save")
            target = root / "checks" / ("batch" + str(rep + 1) + ".json")
            d.value.save_as(target)
            r = json.loads(target.read_text(encoding="utf-8"))
            assert (
                r["status"] == "complete"
                and len(r["rows"]) == 10
                and all(row["reply"] and not row.get("error") for row in r["rows"])
            ), r
            assert all("X01" not in x["sources"] for x in r["rows"])
            assert all(
                row["firstMs"] <= row["totalMs"] and row["outputTokens"] > 0
                for row in r["rows"]
            )
            print(
                "round",
                rep + 1,
                "completed",
                len(r["rows"]),
                "matches",
                sum(row["check"] for row in r["rows"]),
                flush=True,
            )
        assert not errors, errors
        assert all(
            u.startswith((url, "http://127.0.0.1:11434/api/")) for u in requests
        ), requests
        b.close()
finally:
    proc.terminate()
    proc.wait()
