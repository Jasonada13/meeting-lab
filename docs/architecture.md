# Architecture and implementation

## Two designs

**The current design** uses a self-contained page and an optional local web server. The page owns the synthetic records, ranking, pending request, timers, review state and export. The launcher only serves that page. It is small enough to inspect and reproduce on another machine.

**The proposed desktop design** moves capture, recognition, persistent evidence and sign-in behind separate local interfaces. The display consumes source excerpts and streamed drafts. A native process is justified when the experiment needs Windows audio capture, session lifecycle controls or protected credentials. Keep the current page as a regression tool.

## How the current page works

```mermaid
flowchart LR
    Q[Question] --> S[Project filter and local search]
    D[Dated fixtures] --> S
    L[Related records] --> S
    S --> E[Visible evidence]
    S --> P[Short prompt]
    P --> O[Local Ollama]
    O --> R[Streamed reply]
    E --> H[Human review]
    R --> H
    R --> A[Automatic checks]
    H --> X[Optional JSON export]
    A --> X
```

The page and launcher are [index.html](../index.html) and [Start.py](../Start.py). The browser holds all state until a reload. The launcher binds a random loopback port, accepts only the expected Host header and serves `/` or `/index.html`. It has no directory listing or upload endpoint. The file preview never invokes discovery. We observed a rejected request from a file origin during development. A loopback page avoids changing Ollama's origin settings.

### 1. Keep fixtures and expected answers separate

`entries` holds the records with ID, display date, source type, text, project and order. Sixteen belong to Harbour. A seventeenth record in Ridge deliberately contains a plausible answer for a missing purchase order. `docs` filters the active project before matching. This is a fixture guard, not an authentication or tenant security mechanism.

`cases` contains the question, answer key, expected source, fact pattern and contradiction pattern. Only the question and matching evidence enter the generation request. `threads` links six pairs of related records. Their order is supplied by the fixture. The date labels are for display. Nothing discovers corrections automatically.

### 2. Retrieve the history of a decision

`tokens` lowercases English words, removes common words, normalises some inflections, folds thousands separators, and maps number words up to twenty. This intentionally small tokenizer needs separate work for languages, identifiers, units and amounts with other decimal conventions.

`findEvidence` computes a weight for each query term using `log(1 + documentCount / (1 + documentFrequency))`. A matching adjacent pair of filtered terms adds four points. The index uses unique terms in first-occurrence order, so this is a loose phrase match. Scores favour rare terms and neighbouring words.

Candidates must have positive scores and reach 45% of the highest score. The search expands a matched record to its hand-linked history wherever the group fits within three records. It orders the result by fixture order, newest first. A question mentioning an old location can therefore retrieve the replacement. The constants were chosen for the fixture. They are not calibrated probabilities.

The main weakness is that a missing link or an unrelated high-scoring match can exclude a correction. Measure retrieval coverage before comparing language models. Replace linear scans with [SQLite FTS5](https://www.sqlite.org/fts5.html) only when a larger corpus warrants it. Test exact search, aliases and phrase ranking before adding embeddings.

### 3. Ask one installed model for a short reply

`discover` queries [installed models](https://docs.ollama.com/api/tags). The page accepts a short list of local tags, excludes entries marked as remote and filters small placeholders. It uses a fixed loopback URL, omits credentials and refuses redirects. This narrows the test. It cannot attest to how an arbitrary local daemon is configured.

`payload` sets temperature 0, `num_ctx` 2048, `num_predict` 60 and a three-minute keep-alive. It requests `think: false` for the 1.7B Qwen tag. `run` sends a separate unscored warm-up, optionally reads [model placement](https://docs.ollama.com/api/ps), then calls `answer` sequentially. There is no model or network call for evidence-only search.

The system prompt asks for one speakable sentence and a supporting record ID, favours later corrections and distinguishes an outstanding decision from missing information. The answer for an absent topic should be "Not recorded." Model instructions are fallible. Read the evidence before relying on a draft.

`answer` decodes [newline-delimited JSON](https://docs.ollama.com/api/streaming) across arbitrary byte boundaries. It appends content to a text node, records the first nonblank text and requires a final completed event. A failed, empty, incomplete or token-limited reply does not qualify. A request has a 30-second timeout, while the unscored warm-up allows 90 seconds. The much shorter three-second goal is an evaluation criterion. Stop aborts the active request.

### 4. Keep verdicts inspectable

`grade` checks the reply against the expected source, positive patterns and some misleading alternatives. `summary` shows timing, matches and failures. A person can rate each timed answer separately. A custom question can generate a draft without replacing the timed row in the exported batch.

The version 3 export records the model tag, time, selected runtime details when available, timings, fixed questions, retrieved IDs, replies, errors and ratings. The browser creates the download locally. A new batch replaces the previous one in memory. See [data limits](privacy.md) and [verification](../checks/README.md).

## Proposed desktop interfaces

These types describe a future implementation. They do not exist in this release.

| Record | Minimum fields | Owner |
| --- | --- | --- |
| Project scope | Account, tenant, project, approved sources, access revision | Local profile |
| Source revision | Scope, source key, revision, occurrence, observed time, effective time, link, text, state | Importer |
| Decision history | Subject, evidence IDs, proposal or decision status, replaces relationship, review state | Evidence store |
| Speech segment | Session, sequence, revision, start and end times, partial or final text | Recogniser |
| Query snapshot | Session, question ID, final turn revision, evidence IDs and versions | Session coordinator |
| Draft | Query ID, evidence references, text, completion or failure, elapsed times | Inference adapter |

The source key includes provider, tenant, account and item identity. A message edit creates a new revision. Preserve both when policy permits. Mark removal separately and purge affected text from caches. Compare event times in UTC. A newer observation of an older event does not automatically reverse a decision.

```text
importSelected(scope, selection, cursor) -> source revisions and next cursor
search(scope, question, asOf, limit) -> dated evidence with revision IDs
recognise(session, audioFrames) -> stream of partial and final segments
draft(questionSnapshot, cancellation) -> stream of text or terminal status
present(activeQuestion, draftEvent) -> visible update or discard
```

### Ownership and cancellation

One writer publishes a new local index revision after a successful import. Search reads a consistent snapshot. Keep live audio in a short memory buffer and partial text in a separate session store. Do not let a partial transcription edit the evidence store.

When a new question supersedes an old one, cancel the old generation and reject late chunks by question ID. On permission change, discard affected snapshots and drafts even when generation has already begun. A model can propose a sentence. Only the user can decide whether to speak it.

Keep the source quotes visible during a slow draft. If records conflict without a clear resolution, display the conflict with dates. A safe suggestion could be "I have two different dates. Which one did we confirm?" It should never manufacture a resolution.

### Performance decisions to postpone

- Add an embedding model only after a blind set reveals misses that keyword search and explicit relationships cannot fix. Count the extra memory and latency during a call.
- Consider a precomputed project brief only after implementing revision invalidation. It is a derived cache, not evidence.
- Add permitted Microsoft imports outside the answer path. An identity prompt, rate limit or service outage must never block local typing or force a cloud model fallback.
