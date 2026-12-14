# Meeting Lab

Meeting Lab tests how quickly a local language model can answer a meeting question using dated notes and chat messages. It runs on a fictional project called Harbour. You can inspect the evidence, read a one-sentence reply and decide whether you would say it aloud.

**Try this question**

"Should I drive to West Quay?"

The original note says West Quay. A later chat moves the visit to East Quay. The first version found the old location and answered yes. The current version retrieves both records so you can see what changed. That connection is hand-authored in this experiment.

![Meeting Lab showing a changed meeting date, a local answer and both dated records](docs/meeting-lab.png)

## Try it

Download the [repository ZIP](https://github.com/Jasonada13/meeting-lab/archive/refs/heads/main.zip) and extract it, or clone the repository. Open `index.html` in a current Chromium-based browser to try the offline search, questions and answer keys. This mode needs no server or model.

For generated answers, use a machine where you can run Python 3.9 or later and [Ollama](https://ollama.com/download). Start Ollama with a local model installed. The launcher uses only the Python standard library.

```powershell
ollama list
py Start.py
```

On macOS or Linux, run `python3 Start.py`. On Windows, `python Start.py` also works if Python is on your path. The launcher opens a page on a random port bound to `127.0.0.1`. Keep the terminal open until you finish, then press Ctrl+C.

If none of the [supported local models](docs/windows.md#choose-a-model) are installed, `ollama pull qwen3:1.7b` downloads a small starting model. Check your organisation's policy before installing software or transferring model files. The page never downloads a model.

1. Select **Run 10 questions**. Keep the tab visible.
2. Compare each reply with its evidence and answer key. Use **Yes** or **No** to judge whether you would say it in the meeting.
3. Choose **Save results** before the next run. The file contains only the fixed test cases, their replies, ratings and diagnostic data.

Use fictional material only. The application has no microphone, screen, Teams or Microsoft account access. A custom draft sends your typed question and matching records to local Ollama. See [privacy and operating limits](docs/privacy.md) before testing.

## What the prototype established

With Llama 3.1 8B already loaded on an Apple M4 Pro, the median time per reply was **0.56 seconds** across five rounds of ten fixed questions. The 90th percentile was **0.62 seconds**. All 50 replies passed the fixture checks. This small, repeated test excludes speech, display latency and a concurrent call. The [measurements and limitations](docs/benchmark.md) explain what the numbers mean.

**Next experiment**

Repeat the test on a Windows laptop with limited graphics memory while Teams is using the camera. Then test the delay between the end of a spoken question and a usable reply using synthetic audio. The goal is nine useful answers out of ten within three seconds each.

## Where to resume

| If you want to… | Start here |
| --- | --- |
| Reproduce the Windows test or troubleshoot a blocked connection | [Windows field guide](docs/windows.md) |
| Understand the product idea and design choices | [Research notes and decision log](docs/research.md) |
| See how retrieval, streaming and scoring work | [Architecture and implementation](docs/architecture.md) |
| Inspect the measurements and earlier failures | [Benchmark report](docs/benchmark.md) and [example data](examples/) |
| Assess access to chat, Loop notes and transcripts | [Microsoft Teams integration study](docs/teams.md) |
| Plan audio capture, long-term memory and future tests | [Roadmap and handoff](docs/roadmap.md) |
| Check data handling and release boundaries | [Privacy and operating limits](docs/privacy.md) |
| Run the developer checks | [Verification guide](checks/README.md) |

The repository contains one self-contained HTML page, a loopback-only launcher and optional browser checks. It includes no model weights. Live listening, automatic meeting history, and Microsoft sign-in are future work.
