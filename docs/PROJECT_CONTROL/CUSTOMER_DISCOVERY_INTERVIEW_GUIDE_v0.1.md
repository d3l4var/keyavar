# Keyavar — Customer Discovery Interview Guide

| Field | Value |
|---|---|
| Document ID | KEY-DISC-004 |
| Version | 0.1 |
| Status | Draft — research protocol, not an approved product specification |
| Date | 2026-12-23 |
| Scope | Discovery for first commercial proof journey across Baaravar, Khabavar and Yadavar |
| Implementation authority | None |

## 1. Research objective

Determine which recurring, consequential workflow problem is sufficiently evidenced to justify the first Keyavar commercial proof. The research must compare the needs of:

1. Physical/traditional retailers who want to start or improve online sales.
2. Businesses that intend to establish a digital presence or online shop from the outset.

The interviews must not assume that any of A (Baaravar → Khabavar), B (Khabavar → marketplace) or C (Khabavar → Yadavar) is the correct solution. Interviewers should investigate actual workflows and allow evidence to disconfirm all three.

## 2. Research questions

Across both segments:

- What business outcome is the participant trying to achieve?
- What event triggers the workflow?
- Which people and systems participate?
- What are the actual steps, handoffs and records?
- How often does the workflow occur and at what approximate volume?
- Where do delay, re-entry, errors, lost sales or missed communication occur?
- What workaround is used today, and what does it cost in time, money, risk or opportunity?
- What has the participant already tried? Why did it succeed or fail?
- Who owns the process, budget, systems and approval to run a test?
- What would constitute a verifiable improvement?
- What constraints prevent adoption (connectivity, hardware, skills, provider rules, privacy, cost, migration, support)?

## 3. Sampling plan

This is a proposed sampling plan, not a claim that participants have been recruited.

Recruit a deliberately varied initial sample:
- 3–5 physical/traditional retailers at different levels of online maturity.
- 3–5 online-first or digital-presence-seeking businesses.
- Where possible, include both owner/operators and staff who perform the workflow daily.
- Do not recruit only existing users of the three products; include people who use competing tools or manual processes.

After the first 6–10 interviews, review whether the evidence is repetitive or whether a specific segment/workflow needs a second round. Sample size is exploratory, not statistically representative.

## 4. Interview protocol (35–50 minutes)

### Opening (3 minutes)
Explain that the purpose is to understand current work, not sell a product. Ask permission to take notes. Do not request passwords, private customer data or unredacted financial records.

### Recent concrete example (10 minutes)
- "Tell me about the most recent time you had to [participant's own workflow]."
- "What happened first?"
- "What did you do next, and in which system?"
- "Who else was involved?"
- "Can you show a sanitized example or walk through the screens/documents?"

Prefer a recent event over hypothetical future preferences.

### Frequency and consequence (8 minutes)
- "How many times did this happen in the last week/month?"
- "How long did it take?"
- "What went wrong the last time?"
- "What happened because of the delay/error?"
- "How do you currently know the task is complete and correct?"

Capture approximate ranges, not false precision.

### Existing alternatives and constraints (8 minutes)
- "What tools or service providers do you use today?"
- "What have you tried before?"
- "What would make you reject a new system?"
- "Who approves a change and who supports it?"
- "Are there provider/API, account, legal or data restrictions?"

### Outcome and testability (8 minutes)
- "If this workflow improved, what observable result would convince you?"
- "What is the smallest safe test you would agree to?"
- "What data could be shared in sanitized form?"
- "Who could authorize the test?"
- "What must never happen during a test?"

Do not pitch a proposed architecture before the current workflow has been understood.

### Close (3 minutes)
Ask whether any important part was missed, whether a follow-up observation is possible, and whether the participant consents to be contacted again.

## 5. Candidate-specific probes (only after open discovery)

Use these probes only if the participant independently describes a relevant problem. Avoid leading questions.

### A — Product/catalog/price maintenance across accounting and online shop
- How is a product created and updated in the accounting/inventory system?
- How is the same information entered into the online shop?
- How are variants, units, inactive products and price changes handled?
- Who checks an update before it becomes public?
- What happens when one system is unavailable or data is ambiguous?

Evidence of interest is not enough: a safe test requires a representative sanitized catalog and a reviewable staging workflow.

### B — Marketplace listing and channel operations
- Which marketplace(s) does the business actually use or plan to use?
- What listing operations are performed manually?
- What information must be mapped or transformed?
- What is the real pain: listing creation, category mapping, image compliance, stock/price updates, order handling, returns or reconciliation?
- Does the provider permit API automation for this account and workflow?

Do not infer provider access from public API documentation alone.

### C — Business campaigns and calendar/event distribution
- How are campaigns/promotions created, approved and communicated today?
- Which audience should receive them, and how is consent obtained?
- Are campaigns time-bounded, updated or cancelled?
- How do recipients currently track or remember relevant events?
- What would make a calendar notification useful rather than intrusive?

Do not ask to inspect a participant's private calendar or notes.

## 6. Evidence record template

Create one record per interview/observation. Use a pseudonymous participant code. A standalone fill-in copy of this table (with a recruitment tracker, consent block and evidence-register transfer checklist) is `DISCOVERY_INTERVIEW_RECORD_TEMPLATE_v0.1.md` (KEY-DISC-005); if the two ever differ, this guide governs.

| Field | Record |
|---|---|
| Participant code / date | |
| Business segment and online maturity | |
| Participant role in workflow | |
| Workflow name and trigger | |
| Recent example observed | |
| Steps and systems involved | |
| Frequency / approximate volume | |
| Time / cost / risk / opportunity consequence | |
| Current workaround | |
| Existing tools/providers | |
| Evidence artifact (sanitized) | |
| Adoption constraints | |
| Decision-maker / operator / support owner | |
| Smallest safe test | |
| Success measure proposed by participant | |
| Contradictory or disconfirming evidence | |
| Follow-up permission and next step | |
| Researcher confidence and rationale | |

Separate:
- **Observed fact:** directly seen in a workflow or artifact.
- **Participant report:** what the participant says happens.
- **Researcher interpretation:** a hypothesis inferred from the evidence.
- **Open question:** information not yet established.

Do not turn participant preference statements into validated demand.

## 7. Evidence quality and prioritization

Do not calculate a single numeric score until enough comparable evidence exists. For each candidate workflow, record:

- Severity of the business consequence.
- Frequency and volume.
- Strength of current workaround.
- Number and type of independent participants reporting the same problem.
- Whether the workflow was observed or only described.
- Whether representative sanitized data is available.
- Whether required provider/system access is confirmed.
- Whether a safe, reversible, independently verifiable test is possible.
- Named owner for operation, support and incident handling.
- Material risks and disconfirming evidence.

A candidate with high stated interest but no operator, data, access or measurable outcome is not implementation-ready.

## 8. Consent, privacy and research handling

- Obtain permission before recording, photographing screens or retaining artifacts.
- Prefer notes and sanitized examples over raw exports.
- Remove names, contact details, account identifiers, tokens, credentials and customer records.
- Store only data needed to answer the research question.
- Do not copy production data into Keyavar or issue trackers.
- Record whether a participant permits follow-up and whether their statements may be quoted.
- Keep interview records separate from product runtime data.
- Delete or redact artifacts when no longer needed for the agreed research purpose.

## 9. Exit criteria for Discovery

Discovery is ready for an owner decision only when:

1. Both intended customer segments have been represented, or the owner explicitly narrows the initial target.
2. At least one concrete, recent workflow has been observed for each serious candidate under consideration.
3. Frequency and business consequence are documented with appropriate confidence.
4. Existing workaround and alternatives are understood.
5. The smallest safe test, data requirements and access dependencies are known.
6. Operator, approver and support ownership are identified.
7. Disconfirming evidence and reasons not to proceed are documented.
8. The evidence register is updated and the owner can compare candidates without relying on speculative technical scoring.

These criteria are a proposed research gate and require owner review. They do not automatically authorize implementation.

## 10. Current state

No customer interviews, participant recruitment, operational observations or provider access confirmations are claimed by this document. It is a protocol for gathering evidence. Candidate A/B/C selection remains with the owner; D remains valid if the evidence is insufficient.

**Implementation status: BLOCKED.**

## 11. Invitation message (neutral Persian draft — 2026-12-24)

Reusable outreach text for recruiting participants; it names no candidate journey, makes no product claim and offers nothing. Replace `[نوع فعالیت]` with the segment wording.

> سلام، وقتتان بخیر. ما در حال بررسی این هستیم که کسب‌وکارهای [نوع فعالیت] امروز چطور فروش، محصولات و کمپین‌هایشان را اداره می‌کنند و کجا وقت یا فرصت از دست می‌رود. یک گفت‌وگوی ۳۵ تا ۵۰ دقیقه‌ای می‌خواهیم که دربارهٔ روند واقعی کار شماست، نه معرفی محصول؛ هیچ فروش یا درخواست همکاری در آن نیست و اطلاعات حساس ثبت نمی‌شود. خلاصهٔ بی‌نام گفت‌وگو فقط برای اولویت‌بندی کارها استفاده می‌شود. اگر مایل باشید، زمان مناسبی پیشنهاد بدهید.

If a participant asks what will be built: answer that no product decision has been made and the interview exists to compare real workflows; do not pitch A/B/C/D.
