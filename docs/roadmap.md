# Roadmap and handoff

The question that matters is how often a person receives a trustworthy answer before the conversation moves on. Preserve the evidence-only option throughout development. A short, dated excerpt can be more useful than a late or misleading draft.

## Resume here

1. Run [the Windows experiment](windows.md) with a small local model and with the camera active. Keep the first full results file as a baseline.
2. Make a second fictional project with its own supplier, duplicate amounts, changed deadlines and paraphrased questions. Reserve part of it as a blind test. Keep expected answers out of both the prompt and search index.
3. Test transcription with a synthetic recording and known utterance boundaries. Measure the delay through to visible text. This can begin without signing in to any external service.

The current page, ten fixed questions, ten additional phrasings, browser checks and [Mac results](benchmark.md) are complete. Every milestone below is proposed.

## 1. Establish a laptop baseline

Compare `qwen3:1.7b` with `qwen3:4b-instruct` if the machine permits. Start with the same context, output cap and prompts. Compare actual placement, CPU load, time to first content, complete replies, errors and human ratings. Alternate models across five rounds for each condition. Keep screenshots, work logs and exports private.

Proceed to spoken tests if at least nine of ten answers are usable within three seconds and enough time remains for recognition. A result near three seconds leaves almost no margin. If a draft is late, time the evidence-only experience separately. If a draft is wrong, inspect the retrieved source and the model's interpretation separately.

## 2. Replay speech before capturing a call

Use a synthetic speech file, a manually marked end time for each question and an expected fact. Replay at normal speed. Include pauses mid-question, "fifteen" versus "fifty", corrections such as "Monday, sorry, Tuesday", overlapping turns and changes from positive to negative. Run transcription and generation concurrently under representative load.

First compare an English streaming recogniser from [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) on CPU against a small [whisper.cpp](https://github.com/ggml-org/whisper.cpp) model with overlapping chunks. The streaming path can revise partial text. Chunked recognition needs overlap handling and duplicate suppression. Use the same recordings to compare. Evaluate name, amount and deadline accuracy as well as general word error rate.

Record these boundaries on one monotonic clock.

| Event | Why capture it |
| --- | --- |
| Last voiced frame of the question | Starts the user-visible delay even if the recogniser waits for silence |
| Stable transcript | Includes endpoint detection and remaining recognition work |
| Evidence painted | Reveals whether the user can act before a draft exists |
| First meaningful draft text | Excludes blank tokens and empty preambles |
| Complete, supported sentence painted | Ends the useful-answer timer |

A possible starting budget is 500 ms from the last word to stable text, 200 ms of retrieval, and 2,300 ms for the remaining generation and display. These are engineering targets. Parallel work overlaps, so measure wall time directly. Aim to show evidence within one second and meaningful draft text within 1.5 seconds.

Reject any run where the recogniser falls further behind over time. If stale work builds up, drop superseded draft requests and keep recognition current. Do not silently skip difficult questions in the score.

## 3. Build the first Windows interaction

Use a small .NET window, a visible listening state and a keyboard action that answers the latest question. Keep a typed input available. Start, pause and stop must be obvious. Try **Answer**, **Recall evidence** and **Clarify** before adding unsolicited suggestions.

After explicit workplace approval and the required participant notice or agreement, test process-specific Windows audio capture. Microsoft's [application loopback sample](https://learn.microsoft.com/en-us/samples/microsoft/windows-classic-samples/applicationloopbackaudio-sample/) targets a process tree and requires build 20348 or later. Confirm that the actual client emits the expected stream. Browser-hosted calls may share processes with unrelated audio. Stop on ambiguous selection or silence rather than widening capture to the entire desktop.

Rendered remote audio may omit the local speaker. Treat the microphone as a separate opt-in input. Test headsets, output changes, mute, pause, sleep, device removal, client restart, meeting end and unrelated notifications. Use a short in-memory buffer, start with 30 seconds and clear it on stop. Never save raw audio by default.

**Exit check.** A new question cancels the previous draft. Pausing stops frame acquisition. After stopping, no request can repopulate the window with an old answer. Confirm with a synthetic call before any real use.

## 4. Replace the hand-authored history

Start with approved manual imports from synthetic notes and chat. Use one normalisation path for every future source. Preserve source links and revisions. Keep an immutable reference to each permitted version while its retention period lasts.

Build a per-profile text index. Compare full-text search with a version that expands related records. Link likely revisions by explicit message replies, stable document sections and matching project, subject and decision type. Ask a person to resolve uncertain links. Do not merge records just because they share a person or date.

Use the same test set for both paths. Count whether the top three records include the latest supporting evidence, whether the model cites it correctly and whether an irrelevant record crosses project boundaries. Include edits, deletion, late imports, repeated import, permissions changes, disputed approvals and two accounts on the same device. Treat cross-project disclosure as a release blocker.

## 5. Validate Microsoft access separately

Work through the [Teams study](teams.md) one source at a time in an approved test environment. Start with an owned Loop file. Test another initiator, a recurring meeting and a revoked grant before trying automatic sync. Add a chosen chat separately. Record the permissions the organisation actually permits.

Leave transcript and Copilot imports optional. No sign-in or network refresh should be on the path of a live question. If access is refused, the application should still support synthetic and permitted local sources.

## 6. Test preparation and proactive suggestions

Prepare a short brief of recent changes, open actions and likely questions before the call. Attach evidence versions to every fact. Delete stale preparation when newer evidence arrives. Test a prepared brief against retrieval alone on a reserved meeting series.

Allow background search on stable partial text. Generate only after a manual request or a sufficiently reliable final question. Count false activations per meeting, interruptions, corrected answers and times a user preferred the evidence alone. Keep the manual trigger if proactive help distracts more often than it helps.

## Decision record for the next experiment

Record the device class, model and quantisation, placement, test workload, dataset version, run count, failures, median and p90 delay, slowest case, usefulness ratings, and one concrete failure that changed the design. Specify what result would reverse the decision. Publish only anonymised measurements from fictional data.
