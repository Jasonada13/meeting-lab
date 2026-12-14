import json, sys, subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
proc = subprocess.Popen(
    [sys.executable, "Start.py", "--no-browser"],
    cwd=root,
    stdout=subprocess.PIPE,
    text=True,
)
try:
    url = proc.stdout.readline().strip()
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page()
        page.set_default_timeout(3500)
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        calls = []

        def handler(route):
            req = route.request
            headers = {
                "Access-Control-Allow-Origin": url.rstrip("/"),
                "Access-Control-Allow-Headers": "Content-Type",
                "Access-Control-Allow-Methods": "GET, POST",
            }

            def send(body, status=200):
                route.fulfill(
                    status=status,
                    headers=headers,
                    content_type="application/json",
                    body=body,
                )

            if req.method == "OPTIONS":
                return send("")
            if req.url.endswith("tags"):
                return send(
                    json.dumps(
                        {
                            "models": [
                                {"name": "qwen3:1.7b", "size": 1400000000},
                                {
                                    "name": "llama3.1:latest",
                                    "size": 3000000000,
                                    "remote_host": "remote",
                                },
                            ]
                        }
                    )
                )
            if req.url.endswith("ps"):
                return send('{"models":[]}')
            assert req.url.endswith("chat")
            msg = req.post_data_json
            assert msg["model"] == "qwen3:1.7b" and msg["think"] is False
            if not msg["stream"]:
                return send('{"done":true,"message":{"content":"Ready"}}')
            calls.append(msg["messages"][1]["content"])
            if len(calls) == 1:
                return send('{"error":"bad response"}', 500)
            if len(calls) == 2:
                return send('{"message":{"content":"a partial"}}\n')
            if len(calls) == 3:
                return send(
                    '{"done":true,"done_reason":"length","message":{"content":"short"}}\n'
                )
            if len(calls) == 4:
                return send('{"done":true,"message":{"content":" "}}')
            if len(calls) == 5:
                return send('{"done":true,"message":{"content":"48 hours. [H99]"}}')
            return send(
                '{"done":false,"message":{"content":"<b>literal"}}\n{"done":true,"message":{"content":"</b>"}}'
            )

        page.route("http://127.0.0.1:11434/api/**", lambda r: r.abort())
        page.goto(url)
        page.locator("#hint").filter(has_text="unavailable").wait_for()
        assert page.locator("#run").is_disabled()
        page.unroute("http://127.0.0.1:11434/api/**")
        page.route("http://127.0.0.1:11434/api/**", handler)
        page.click("#refresh")
        page.locator("#run:enabled").wait_for()
        assert page.locator("#model option").count() == 1
        page.click("#run")
        page.locator("#save:visible").wait_for()
        assert len(calls) == 10 and all(
            "K95" not in c and "X01" not in c for c in calls
        )
        assert page.locator("#review").is_hidden()
        page.locator("#questions button").nth(5).click()
        assert (
            page.inner_text("#draft") == "<b>literal</b>"
            and not page.locator("#draft b").count()
        )
        page.click("#no")
        page.fill("#ask", "Unrelated fictional question, do not export")
        page.press("#ask", "Enter")
        page.click("#generate")
        page.locator("#generate:enabled").wait_for()
        with page.expect_download() as d:
            page.click("#save")
        report = json.loads(d.value.path().read_text(encoding="utf-8"))
        assert "Unrelated fictional" not in json.dumps(report)
        assert report["summary"]["errors"] == 4 and report["summary"]["reviewed"] == 1
        assert (
            report["rows"][5]["review"] == "no"
            and report["summary"]["matchedWithin3s"] == 0
        )
        assert not errors, errors
        print(
            "Connection failure, retry, remote model filter, truncated and empty replies, bad citation, safe text, manual rating and export isolation passed"
        )
        b.close()
finally:
    proc.terminate()
    proc.wait()
