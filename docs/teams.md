# Microsoft Teams integration study

This is a research plan. No Microsoft app registration, permissions, API calls against a tenant or workplace content are included. The prototype works without a Microsoft account.

The question to settle first is whether an approved application can retrieve the same edited note a participant can see. Seeing an item in Teams does not establish that an app has permission to download it. A live local answer must also work when a network request fails.

## Distinguish the sources

| Source | What it represents | Candidate access path |
| --- | --- | --- |
| Facilitator notes | Editable notes that people can correct during or after the meeting | Read an authorised Loop file and convert it to HTML. [Teams support](https://support.microsoft.com/en-us/teams/copilot/facilitator-in-microsoft-teams-meetings) |
| Meeting chat | Individual messages, including later corrections and replies | User-selected meeting chat, then [list messages](https://learn.microsoft.com/en-us/graph/api/chat-list-messages?view=graph-rest-1.0) |
| Transcript | Spoken material from a meeting for which transcription was available | [Post-meeting transcript retrieval](https://learn.microsoft.com/en-us/microsoftteams/platform/graph-api/meeting-transcripts/overview-transcripts) |
| Copilot meeting insights | Generated notes, action items and other derived content | [Meeting AI Insights](https://learn.microsoft.com/en-us/microsoftteams/platform/graph-api/meeting-transcripts/meeting-insights), subject to eligibility |
| Current speech | Audio from the active call | Separate approved local recognition experiment. Do not wait on the post-meeting APIs. |

Give each source a visible label. When the summary conflicts with a later written correction, show both records and their dates. Do not silently treat an inferred action as an agreement.

## First proof with no API

Use an invented meeting with a changed date, a disputed price and an unanswered question. Prepare short notes and a handful of messages. Record a project identifier, meeting occurrence, source, date and text for each. In a future importer, show a preview of what will be kept and let the user exclude material. The current release uses only built-in fixtures.

For real data, obtain approval for copying and local processing first. If policy disallows importing the material, stop at synthetic examples.

## Proposed Graph pilot

Use a separate, approved [desktop public client](https://learn.microsoft.com/en-us/entra/identity-platform/scenario-desktop-app-configuration). Keep sign-in and tokens in the desktop process. Start with one user and one source. Request permissions when a user enables the corresponding feature. Tenant [consent policies](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/configure-user-consent) can require an administrator even when a permission permits user consent.

### Editable notes

Microsoft stores the file in the **Meetings** folder of the OneDrive belonging to whoever started Facilitator. That person can differ from the meeting organiser. Microsoft treats the data as transcript material. [Facilitator storage](https://learn.microsoft.com/en-us/microsoftteams/facilitator-teams)

1. Start with a synthetic meeting where the authorised test user initiated Facilitator. Confirm that the note in Recap is the expected file.
2. Let the user select the file. For their own drive, investigate [listing folder contents](https://learn.microsoft.com/en-us/graph/api/driveitem-list-children?view=graph-rest-1.0) with delegated `Files.Read`. Store a stable drive and item identity. A folder name or meeting subject alone is ambiguous.
3. For a known item in the user's drive, test `GET /me/drive/items/{item-id}/content?format=html`. Microsoft lists `loop` as a source extension for HTML conversion in [Graph v1.0](https://learn.microsoft.com/en-us/graph/api/driveitem-get-content-format?view=graph-rest-1.0). Conversion support does not guarantee that a particular protected document is readable.
4. Extract bounded text from headings, lists and tables. Discard active markup and embedded resources. Compare the result with a manually edited line in Teams. Edit the line again and verify a refresh replaces the searchable version.
5. Repeat with another person initiating Facilitator. Do not assume `Files.Read` covers their file. The [shared-item lookup](https://learn.microsoft.com/en-us/graph/api/shares-get?view=graph-rest-1.0) documents `Files.ReadWrite` as its least delegated permission. Do not request write access just to resolve a link. Consider [explicit grants to selected files](https://learn.microsoft.com/en-us/graph/permissions-selected-overview) with an administrator, or retain an approved manual path.

Questions to resolve include meeting-to-file discovery across recurring calls, edits after a meeting, sensitivity labels, incomplete exports, and revocation. Do not infer a stable relationship from an HTML fragment in a chat card.

### Meeting chat

A delegated client can [list chats](https://learn.microsoft.com/en-us/graph/api/chat-list?view=graph-rest-1.0) with `GET /me/chats`. Display the meeting chats for selection. Read messages only for a chosen chat using `GET /chats/{chat-id}/messages`. The [message endpoint](https://learn.microsoft.com/en-us/graph/api/chat-list-messages?view=graph-rest-1.0) lists delegated `Chat.Read` for work or school accounts.

The picker limits application behaviour. The permission is broader than a single thread. [Resource-specific consent](https://learn.microsoft.com/en-us/microsoftteams/platform/graph-api/rsc/resource-specific-consent) lists `ChatMessage.Read.Chat` as app-only for an installed Teams app. It is a different deployment model. If broad delegated access is unacceptable, keep the manual option.

For a first sync, bound the date range and page count. Follow pagination until the approved window is complete. For incremental reads, pair a `lastModifiedDateTime` filter with ordering by the same field, as required by the endpoint. Re-read an overlap and deduplicate by source key and revision. Retain parent references where available. Make an explicit plan for removals and revocation. A timestamp filter alone cannot establish continued access.

Do not mix channel messages, meeting chat and unrelated private chats. A recurring meeting can share a thread across multiple dates. Preserve the occurrence and distinguish messages sent before, during and after each call.

### Transcripts and generated insights

Microsoft's [transcript listing](https://learn.microsoft.com/en-us/graph/api/onlinemeeting-list-transcripts?view=graph-rest-1.0) lists delegated `OnlineMeetingTranscript.Read.All` for eligible work or school accounts. Test the meeting type, policy, role and availability before proposing it. Treat the returned transcript as a historical source.

The [Copilot insights endpoint](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/ai-services/meeting-insights/callaiinsight-get) lists `OnlineMeetingAiInsight.Read.All`. Microsoft's [availability guidance](https://learn.microsoft.com/en-us/microsoftteams/platform/graph-api/meeting-transcripts/meeting-insights) describes a Microsoft 365 Copilot licence requirement, excludes channel meetings and allows up to four hours after the meeting. A generated summary cannot stand in for an edited Loop page.

## Acceptance checks before using a work account

- A denied permission leaves the synthetic project functional. No background retries expand the scope.
- A changed note is replaced once. Repeating the same import leaves search results unchanged.
- A missing page, revoked grant, account switch or expired authorisation makes affected evidence unavailable until access is verified.
- The model cannot cause a Graph call, write back to Teams or expand the selected projects.
- A dropped network connection does not stall the local answer. Show which sources are absent or stale.
- Imported HTML cannot start a request, execute a script or insert model instructions. No raw payloads, signed download URLs or credentials appear in diagnostics.

Consult the current Microsoft documentation and the organisation's actual configuration before implementation. This design deliberately excludes subscriptions, mailbox reads, meeting bots and automatic posting.
