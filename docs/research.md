# Research notes and decision log

## The problem

A colleague asks whether a supplier review is still happening on Friday. The answer is spread across a meeting note and a later correction in chat. A useful assistant can expose that change while the colleague is still speaking. It should show which record supports the answer and leave the decision to the person in the meeting.

The product reference was Cluely's description of [live questions and suggested actions](https://docs.cluely.com/feature/liveinsights) and [retrieval of earlier conversations](https://cluely.com/blog/people-search-live). Those public descriptions informed the use cases. Meeting Lab is an independent implementation. No proprietary assets, client installation or vendor performance claims were used.

## What to prioritise

| Situation | Useful output | Failure to avoid |
| --- | --- | --- |
| A direct question | One sentence and the best source | A long answer that arrives after the subject changes |
| A disputed commitment | Original wording and the later correction | Treating a proposal as an agreement |
| A fact check | The exact amount, unit, date or owner | Guessing from another project |
| A missed minute | A brief recap of confirmed turns | Presenting a draft transcript as settled |
| Meeting preparation | Unresolved actions, owners and likely questions | Treating an earlier summary as current evidence |

The first three can be investigated in the text prototype. Catch-up and preparation remain design goals. No feature sends a reply, accepts a task, updates commercial state or posts into a meeting.

## Choices and trade-offs

| Decision | Why | When to revisit |
| --- | --- | --- |
| Browser page plus a tiny Python launcher | Makes the timing question easy to reproduce before choosing a desktop stack. Direct file access keeps offline search available. | A native window, keyboard shortcut or per-process audio becomes necessary. |
| Local desktop companion for the proposed audio phase | Can keep recognition, evidence and generation on the endpoint. | An organisation requires a centrally managed Teams app or forbids local capture. |
| Evidence during generation | A reader can use the dated source while a model is busy or unavailable. | Test whether showing two revisions initially distracts more than showing the latest with an expandable history. |
| Search a selected project | The same supplier can belong to several projects. | Only widen scope through an explicit project choice. |
| Search before summarising | A short prompt limits model work. Retrieval errors stay visible. | Add semantic retrieval only if held-out paraphrases justify its memory and timing costs. |
| Separate current speech from historical notes | Partial words change. Historical records need provenance, versioning and access checks. | Reconsider persistence only for a defined, approved use case. |
| Manual import before automatic sync | Proves usefulness with synthetic data and no tenant permissions. | Test a separately approved read-only connector after the local path works. |

A Teams-native media bot was considered. Microsoft's production requirements include Windows Server in Azure for application-hosted media bots. That conflicts with a laptop-only deployment. [Microsoft media bot requirements](https://learn.microsoft.com/en-us/microsoftteams/platform/bots/calls-and-meetings/requirements-considerations-application-hosted-media-bots)

## Techniques worth testing

**Use preparation time.** Before the meeting, build an approved project brief. Extract open questions, likely terminology, disputed decisions, owners and blockers. Keep a source ID for each item. Invalidate derived text whenever a record changes, disappears or becomes inaccessible. A larger model can prepare a brief asynchronously if local memory permits. Unload it before reserving memory for live inference.

**Retrieve before the speaker finishes.** Update candidate evidence on stable partial phrases. Reuse results only if the final question still agrees on subject, number and negation. "Can we approve" and "can we not approve" must not share an answer. Avoid launching a generation on every partial word.

**Separate search from wording.** Dates, product codes and names favour exact matching. A small model can phrase retrieved facts. If search misses paraphrases, compare full-text retrieval with an optional local embedding index. Keep project and access filtering ahead of both searches. Measure whether it improves correct source recall on unseen questions.

**Prefer an explicit trigger first.** A hotkey for the most recent question is easier to evaluate than automatic interruption. Add proactive suggestions only after measuring unwanted activations, missed questions and stale cards.

**Allocate resources under load.** Start with a streaming recogniser on CPU and one short-context model on GPU. Compare CPU-only and mixed placement on the same device. Check placement after the model has loaded. An idle model leaderboard cannot predict a call with camera effects, recognition and generation competing for memory.

## Open questions

- Does the dated excerpt alone outperform a drafted sentence for numbers and deadlines?
- How often do users need earlier meetings with a different organiser, a different series link or a shared channel?
- Can revision links be inferred with enough precision to avoid merging unrelated decisions? Can a reviewer correct a link without rewriting the source?
- How often is an interruption useful enough to justify automatic triggering?
- Which data is an approved local copy allowed to retain after the meeting or an access change?

Record new evidence in [the benchmark report](benchmark.md) and use the [roadmap](roadmap.md) to decide what to build next.
