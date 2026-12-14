# Windows field guide

## What to find out

Can a Windows laptop sustain short, supported answers while a meeting is running? The target class is a machine with 32 GB system RAM and limited dedicated graphics memory. The Windows timing result is still open. RAM capacity alone cannot predict it.

Use synthetic data. No Microsoft sign-in, access token, microphone permission or workplace content is necessary. Start with the [offline preview](../README.md#try-it) on machines where local model execution is unavailable.

## Choose a model

| Installed tag | Why try it | Evidence so far |
| --- | --- | --- |
| [`qwen3:1.7b`](https://ollama.com/library/qwen3:1.7b) | First choice on a constrained GPU. The app requests `think: false`. | Model listing about 1.4 GB. Windows timing unknown. |
| [`qwen3:4b-instruct`](https://ollama.com/library/qwen3:4b-instruct) | Compare if the smaller model gets revisions or citations wrong. | Model listing about 2.5 GB. Windows timing unknown. |
| [`llama3.1:latest`](https://ollama.com/library/llama3.1) or `llama3.1:8b` | Reference model when memory permits. | The Mac trial used the 8B Q4_K_M build under the latest tag. |

These sizes describe downloads. Runtime memory also depends on context, the inference runtime, and other applications. A tag can change. Check the model digest in a saved result before treating two runs as equivalent. Ollama describes [context size and placement](https://docs.ollama.com/context-length) and [supported hardware](https://docs.ollama.com/gpu).

## First run

1. Use an approved installation of Python and Ollama. Extract the entire repository before running the launcher.
2. Start Ollama. To disable its cloud features, set `OLLAMA_NO_CLOUD=1` in the environment used by the Ollama **server**, then restart that server. Changing a terminal variable may leave an existing tray application unaffected. See [Ollama's local-only setting](https://docs.ollama.com/faq).
3. Run `ollama list`. If needed and permitted, run `ollama pull qwen3:1.7b` once. It needs internet access to download the model.
4. In a terminal at the repository root, run `py Start.py`. If the browser does not open, copy the printed loopback address into Edge or Chrome. `py Start.py --no-browser` prints the address without launching the browser.
5. Select **Find Ollama** after starting or changing models. Choose a model from the list, then select **Run 10 questions**. The launcher serves only the page. Ollama runs separately.
6. During generation, run `ollama ps` to see placement. If available, use `nvidia-smi --query-gpu=name,memory.total,memory.free --format=csv` to record the GPU and free memory. If the tool is unavailable, use Task Manager's Performance tab. Record only what the experiment needs.
7. Review the answers, save the JSON, and close the terminal with Ctrl+C when finished. The Ollama service has its own lifecycle.

## Compare like with like

Use the same power mode, camera settings, background effects and foreground tab for every round. Begin with a quiet machine. Repeat with an approved Teams camera preview or a synthetic test call. A preview is a lighter workload than a real call. Record the exact condition.

For a comparison, alternate models A and B for at least five rounds each. Keep the unscored warm-up separate and inspect load time within each scored request. A model swap or memory pressure can reload weights. Try the same short prompts before experimenting with larger contexts.

| Round | Workload | Model and placement | Startup | Median complete | p90 complete | Errors | Usable in 3 s | Wrong commitments |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Idle | | | | | | /10 | |
| 2 | Camera preview | | | | | | /10 | |

Mark **Yes** only when a reply is accurate, timely and safe to say. For a missing fact an explicit abstention is a useful reply. A confident wrong amount, owner, approval, date or location is a serious failure. Keep the evidence visible if generation stalls. Use [the report definitions](benchmark.md#reading-the-timings) to read the export.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| Offline preview and disabled buttons | Opening `index.html` directly deliberately disables generation. Run the launcher instead. |
| No model listed | Confirm the daemon is running on `127.0.0.1:11434`, check the exact tags above and select **Find Ollama**. Remote models and small placeholder entries are filtered out. |
| First reply takes much longer | Compare the separate warm-up and per-request load times. Preload before a meeting. |
| Fast first words, slow completion | Check output length and generation time. Compare the smaller model. |
| Long delay before the first word | Check model placement, prompt time and system load. Reduce competing work and retest under the same conditions. |
| A specific correction is missing | Inspect the retrieved records first. A larger model cannot use evidence it never received. |
| An approved test cannot connect | Use evidence-only mode. Keep browser, firewall and corporate controls intact. |

The page does not support remote Ollama hosts. Do not expose the daemon to a network or allow wildcard browser origins to run this experiment.
