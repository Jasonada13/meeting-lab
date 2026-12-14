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
questions = [
    ("Can I tell people Friday is still correct for our supplier meeting?", "H12"),
    ("Do I go to Rory for the drawings?", "H09"),
    ("Did we get the full £22,000?", "H10"),
    ("Should I drive to West Quay?", "H13"),
    ("How long before a change must we notify the carrier?", "H08"),
    ("Can I offer the customer seven percent off?", "H15"),
    ("What time does the safety induction start?", "H07"),
    ("Are we still shipping twenty prototypes?", "H16"),
    ("What’s holding up the launch?", "H14"),
    ("Has the van registration been provided?", None),
]
try:
    url = proc.stdout.readline().strip()
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page()
        page.set_default_timeout(35000)
        page.goto(url)
        page.locator("#run:enabled").wait_for()
        page.select_option("#model", "llama3.1:latest")
        rows = []
        for question, expected in questions:
            page.fill("#ask", question)
            page.press("#ask", "Enter")
            assert page.inner_text("#question") == question
            page.click("#generate")
            page.locator("#generate:enabled").wait_for()
            answer = page.inner_text("#draft")
            matches = page.locator("#sources strong").all_inner_texts()
            assert expected in matches if expected else not matches, (question, matches)
            assert answer and not page.locator("#draft.warn").count(), (
                question,
                answer,
            )
            rows.append(
                dict(
                    question=question, expected=expected, sources=matches, answer=answer
                )
            )
        b.close()
    print(json.dumps(rows))
    (root / "checks" / "transfer.json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8"
    )
finally:
    proc.terminate()
    proc.wait()
