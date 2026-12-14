# Privacy and operating limits

This is a synthetic-data research tool. Keep real conversations, client records, company documents and credentials out of this build.

## What runs today

| Action | Data path |
| --- | --- |
| Open `index.html` as a file | The page reads embedded fixtures. It makes no HTTP requests in the tested preview. |
| Run `Start.py` | Python listens on a random loopback port and serves the HTML document. It does not receive draft requests or browse directories. |
| Find Ollama | The browser asks the local service for installed tags. The list is filtered against supported tags and remote metadata. |
| Find evidence | Search runs in page memory against the selected fictional project's records. |
| Draft with Ollama | The browser sends the question, system instruction and retrieved text to `127.0.0.1:11434`. Model output is rendered as text. |
| Run 10 questions | The page requests a warm-up, asks for model placement if available and submits the built-in cases sequentially. |
| Save results | The browser writes a JSON download with the timed cases, replies, reviews, diagnostics, time and model information. Custom drafts are excluded. |

The page never signs in to Microsoft, captures audio, reads a screen, imports files or sends a message. It does not require an API key. The page's content security policy restricts network connections to the local Ollama endpoint. The launcher has no user authentication. Loopback is shared with local software and is not a tenant boundary.

## What local operation cannot promise

The browser, operating system and Ollama daemon have their own storage and networking behaviour. The page does not control model downloads, service logs, browser extensions, crash reports, cloud-synchronised downloads or other processes on the machine. Use an approved environment. Disable cloud features in the server configuration where appropriate. [Ollama local-only documentation](https://docs.ollama.com/faq)

Keep the default loopback binding. Do not relax CORS, open inbound ports or paste access tokens into a prompt. The prototype lacks an encrypted evidence store, an identity boundary and a retention engine. Reloading clears page state but cannot erase a downloaded report or a copy saved by another application.

## Before adding real data

- Establish who authorises the source, local processing, retention, deletion and export. Respect meeting restrictions and notify participants as required. Existing Teams notices do not automatically cover a separate local application. [Teams participant agreement settings](https://learn.microsoft.com/en-us/microsoftteams/participant-agreement-recording-transcription)
- Separate each signed-in profile and project. Keep credentials in an OS-protected store outside the page. Verify access before indexing and retrieval. Make revoked or expired sources unavailable and remove affected derived text, search results and cached answers.
- Use approved encrypted local storage for any retained material. Keep audio ephemeral and listening off until explicitly started. Stop and clear buffers on pause, logout, meeting end or capture failure.
- Treat transcripts, HTML, chat and generated text as untrusted. Parse bounded text, discard active content and prohibit model-controlled network access, automatic meeting actions or outgoing messages.
- Provide a visible source date, link, author when appropriate and uncertainty state. Distinguish a suggestion from an approval. Require confirmation before relying on a consequential decision.
- Keep raw questions, recordings, message bodies, private URLs, file paths, access tokens and identifying diagnostics out of public issues, logs, screenshots and Git. Review exports manually before sharing. Ignore rules are only a convenience.

A safe failure is an evidence-only view, an explicit "not recorded" answer, a request for clarification or a disabled source. A silent switch to a remote model, broader capture, wider permissions or unrelated data is unacceptable.
