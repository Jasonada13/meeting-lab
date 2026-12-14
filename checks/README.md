# Verification guide

The app needs only Python's standard library and an installed local model for generation. Developer checks use the Python bindings for Playwright and Chromium. Run these from the repository root in a virtual environment. The original checks used Python 3.13 and Playwright 1.53.0.

```sh
python -m venv .venv
```

Activate the environment using your normal shell procedure. On Windows PowerShell use `.\.venv\Scripts\Activate.ps1` where permitted. On macOS or Linux use `source .venv/bin/activate`. Then install the optional test dependencies.

```sh
python -m pip install playwright
python -m playwright install chromium
python checks/preview.py
python checks/faults.py
```

The install steps download packages. The first two checks need no live model.

- `preview.py` opens the file, walks the ten examples, checks older details retrieve corrections, excludes a different project, checks a narrow viewport and rejects HTTP requests.
- `faults.py` intercepts the local Ollama endpoints. It exercises unavailable service recovery, remote model filtering, incomplete, truncated and empty streams, errors, an invalid citation, text rendering, human ratings and export isolation. The responses are synthetic test doubles.

## Real inference

Start local Ollama and install `llama3.1:latest` if appropriate. Both live scripts explicitly select that tag to reproduce the original experiment. Use the browser interface to compare other supported models.

```sh
python checks/live.py 1
python checks/transfer.py
```

- `live.py` launches `Start.py --no-browser`, checks that unrelated paths are denied, runs the browser test and reads the downloaded JSON. It asserts a complete stream, token counts, timing order, isolation and request destinations. It prints the automatic match count. Read individual answers to assess meaning. Replace `1` with `5` for five rounds.
- `transfer.py` tries ten additional phrasings, checks the expected records are retrieved and captures the replies for review. Compare them with [the historical examples](../examples/retrieval.json). Its assertions cannot establish that a generated answer is true.

The scripts run with Python assertions enabled. Do not use `python -O`. They terminate their own page servers and leave Ollama running. Images, per-round reports and rephrased outputs go under `checks/` and are ignored by Git. Copy them somewhere private before a later run overwrites them. Only publish reviewed, fictional data.

Also check cancellation manually. Select **Run 10 questions**, select **Stop** during generation and confirm the page reports a stopped test. You should be able to start again. Incomplete runs must stay out of latency comparisons.
