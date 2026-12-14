# What the prototype measured

On an Apple M4 Pro with Llama 3.1 8B already in memory, a complete one-sentence reply took a median **560.5 ms**. The slowest of 50 responses took **697.1 ms**. Prompt processing and generation occupied almost all the measured wait. The initial warm-up in a separate preliminary run took **7.97 seconds**. Load the model before a call.

The benchmark exercised text retrieval and generation. It leaves the harder question open. Can the whole system hear a speaker, resolve an ambiguous question and display the right answer in time on a Windows laptop?

## Test conditions

- macOS, Apple M4 Pro, 24 GiB unified memory. Chromium 138 ran headless. Other desktop processes were active.
- Local Ollama, `llama3.1:latest`, 8B, Q4_K_M. Ollama reported full GPU placement. The label `latest` can point to different weights later.
- Five consecutive warm rounds. Each ran the same ten fictional questions in the same order. One additional unscored warm-up request preceded each round.
- Temperature 0, 2,048-token context, 60-token generation limit and three-minute keep-alive. Each answer received at most three dated records. The final prompts contained 122 to 176 input tokens. Replies contained 4 to 18 tokens.
- No microphone, speech recognition, camera workload, network search, Microsoft account, display paint timing or human reading time.
- [Per-question timings, sources and replies](../examples/benchmark.json). The JSON keeps one copy of each distinct answer because the five rounds produced identical replies and source lists. It omits timestamps and machine identifiers.

## Reading the timings

The timer starts immediately before the local search. The browser updates the evidence elements, requests a streaming reply and records the first nonblank content. It stops on a completed, nonempty stream. These measurements exclude the time to paint the display. Server counters describe work inside this interval. Do not add them to the browser total. [Ollama chat response fields](https://docs.ollama.com/api/chat)

| Metric, milliseconds | Minimum | Median | 90th percentile | Maximum |
| --- | ---: | ---: | ---: | ---: |
| Search and evidence elements | 0.0 | 0.1 | 0.3 | 0.5 |
| First nonblank text | 111.5 | 282.3 | 295.1 | 300.3 |
| Complete reply | 180.8 | 560.5 | 620.0 | 697.1 |
| Server model load per request | 1.1 | 1.3 | 1.9 | 2.9 |
| Server prompt evaluation | 104.3 | 275.1 | 288.0 | 291.2 |
| Server generation | 68.2 | 283.8 | 382.2 | 402.0 |

A zero search duration means the browser clock could not resolve the interval. This test searched 16 active records. It says little about searching a large archive. The two server stages had similar median costs. A longer prompt or output changes that balance.

| Round | Warm-up, ms | Median complete, ms | p90 complete, ms | Range, ms | Automatic matches under 3 s |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 132 | 559.5 | 613.9 | 185.4 to 687.1 | 10/10 |
| 2 | 104 | 571.5 | 620.0 | 180.8 to 666.6 | 10/10 |
| 3 | 96 | 560.3 | 614.9 | 181.7 to 682.1 | 10/10 |
| 4 | 105 | 558.4 | 619.7 | 187.8 to 697.1 | 10/10 |
| 5 | 116 | 558.5 | 617.1 | 189.0 to 695.7 | 10/10 |

The pooled median averages the two middle timings. The pooled p90 uses item 45 of 50 ordered times. The page uses nearest rank for each round. Values here use the original observations before rounding. Recalculating from rounded JSON can change the last decimal.

The final runs had zero failed streams. In general a failed case counts against the ten-question target. The p90 calculation uses completed replies, so always read it alongside the failure count. A stopped test is incomplete.

## What went wrong

1. **Search found both dates, but generation abstained.** The first prompt returned "Not recorded" for a supplier review that had moved from Friday to Monday. We asked the model to explicitly correct outdated premises and distinguish pending decisions. We also made the automatic check reject unsupported abstentions when evidence exists.
2. **Similar words pulled in an unrelated discount.** The supplier had both a review date and a commercial request. Phrase scoring and a relative cutoff reduced irrelevant matches.
3. **Old details hid newer decisions.** Rephrasing ten questions exposed three stale answers. A search for a former location correctly matched the old chat and missed the correction. The model confidently repeated the old fact.

| Rephrased question | Initial evidence and problem | Revised result |
| --- | --- | --- |
| Is Friday still correct? | H01 only, pending sign-off | H12 and H01, Monday confirmed |
| Did we get the full £22,000? | H03 only, original request | H10 and H03, £18,400 approved |
| Should I drive to West Quay? | H04 only, wrong location | H13 and H04, East Quay |

We grouped related records by hand and normalised number words. Each retest included the changed record. Read [all ten before-and-after cases](../examples/retrieval.json). These cases guided development, so they cannot serve as an independent accuracy evaluation.

## What counts as useful

The automatic check looks for fact patterns, contradictions and expected record IDs. It can reject a correct sentence mentioning an earlier amount, or accept a misleading sentence that happens to contain the right tokens. A person should rate the answer separately. Human ratings in the timed export were left blank. Inspection of the ten distinct replies found the expected corrections, the outstanding approval, and the missing purchase order.

For the next test, reserve unseen questions before tuning. Include nicknames, interruptions, conflicting messages with similar dates, revoked items and projects sharing the same supplier. Score retrieval, factual support, abstention, time and subjective usability separately. Compare against a baseline showing the dated excerpt alone.

There is no measured winner between the laptop model candidates and no measured Windows, speech or Teams latency. Follow the [Windows guide](windows.md) for that comparison.
