# AI opportunity assessment: customer requests at Tandem

## Summary

1. Tandem's support process was designed in 2024 for 120 requests a month (TESTIMONY); today's volume is unknown, with sources from 33 (DATA) to over 250 (TESTIMONY).
2. Only one of seven steps, writing the answer, adds value for the customer; the rest is sorting, searching, chasing details and waiting for days.
3. Of seven opportunities, start with the weekly report: it takes 2–2.5 hours every Sunday, worth at most $15,600–19,500 a year at an example $150 an hour, and only one person can produce it (TESTIMONY).
4. In the sample, 17 of 100 requests repeat an earlier one (DATA), but the file conflicts with the team's own account, so this does not yet support a decision about a fifth hire.
5. Next step: Michal Levi times the report on three Sundays, counts one full month of requests, and confirms where the file comes from.

## Background and sources

- **The company:** Tandem, an Israeli SaaS company with about 40 employees and about 180 business customers (TESTIMONY). It sells a platform for managing customer requests.
- **The team (TESTIMONY):** Michal Levi (team lead and process owner), Omer Ben-David and Noa Sharabi (agents), Daniel Azoulay (technical support).
- **Around the team (TESTIMONY):** Shira Edri (Finance), Ron Malka (Product), Itai Gross (Engineering). Yael Cohen, VP Customer Success, commissioned the assessment.
- **`customers.csv`:** 100 customer requests from 20 May to 17 August 2026 (DATA). It has no times, owners, statuses or handoffs.
- **`process-notes.md`:** an interview with Michal Levi, the official procedure of February 2024, shift handovers and an email thread. Everything in it is TESTIMONY.

Marks: **DATA** is counted from the file, **TESTIMONY** was said by someone, **NO DATA** means no source gives the number.

## Testimony against data

| Topic | What the testimony says | What the data shows | What we do with it |
|---|---|---|---|
| Monthly volume | TESTIMONY: 120 in the procedure, "about 200" at the peak, "over 250" last month | DATA: 100 requests in 90 days, about 33 per 30 days | Keep all four values and calculate with none of them alone |
| Repeated requests | TESTIMONY: "a large share", "I can't prove it" | DATA: 34 of 100 form 17 pairs with the same text, so 17 repeat an earlier request. No pair comes from the same customer | Report 17 of 100, with the doubt about the file |
| Phone and WhatsApp | TESTIMONY: "maybe a third? Maybe more" | DATA: 35 of 100: phone 20, WhatsApp 15 | The estimate fits the file |
| Categories | TESTIMONY: 4 in the procedure; Michal sorts into 3 | DATA: 3: support 45, feature request 32, pricing 23 | A decision for Michal Levi and Yael Cohen |
| Entering phone and WhatsApp requests | TESTIMONY: the procedure says "immediately", Michal says "from memory, if I remember" | NO DATA: the file has no entry times | Map what Michal describes |

**Can the file be trusted?**

- **100 requests over 90 days do not fit the volume the team reports.** At 250 a month, the last hundred requests would cover about 12 days (100 ÷ 250 × 30), not 90 (DATA).
- **Three statements can be checked, and none matches.** July: "over 250" (TESTIMONY) against 26 in the file (DATA). Phone requests on 12 August: 3 (TESTIMONY) against 0 (DATA). The weekend up to 16 August: 23 (TESTIMONY) against 5 (DATA).
- **The dates do not fit either.** Michal Levi said on 5 August that she already had the export, yet 15 of its rows are dated 6 to 17 August (DATA).
- **The messages look constructed.** Without greetings and sign-offs there are 83 different texts, and none appears more than twice (DATA).

So percentages from the file describe the file. They are not yet proof about Tandem.

**The answer to Yael's question:** 17 of the 100 requests in the sample repeat an earlier one word for word, apart from the greeting and sign-off (DATA). The real share at Tandem is NO DATA until the file's origin is confirmed.

## Process map

| Trigger | Step | Actor | Handoff or wait | Output |
|---|---|---|---|---|
| A customer writes or calls on one of five channels | 1. Intake. Email, chat and web form arrive on their own; phone and WhatsApp are typed in by hand | The system (DATA: 65 of 100) / Michal Levi and Noa Sharabi (DATA: 35 of 100) | Waits for the morning triage at 8:15 (TESTIMONY) | A row in the system; some phone rows are completed later from memory |
| Michal opens the table at 8:15 | 2. Triage. Decide fault, pricing or feature request, and assign | Michal Levi; Omer Ben-David or Noa Sharabi when she is away | Handed to an agent "within an hour" (TESTIMONY) | A classified request with a named owner |
| An agent opens the request | 3. Look for an earlier answer: 2024 Google Doc, then the old Gmail box, then the team WhatsApp group | Omer Ben-David / Noa Sharabi | Waits for the group to reply: NO DATA | An earlier answer, or a decision to write a new one |
| Details are missing, in "half the requests" (TESTIMONY) | 4. Ask the customer for a screenshot, account ID or version | The agent who owns the request (Omer Ben-David / Noa Sharabi), then the customer | 1–2 days; some customers never reply (TESTIMONY) | The details, or a request closed without a solution |
| The answer depends on someone outside the team's queue | 5. Hand off: pricing to Finance, complex faults to technical support and Engineering, ideas to Product | Shira Edri / Daniel Azoulay, then Itai Gross / Ron Malka | Finance 2–3 days, up to a week before quarter end; Engineering unknown; Product does not answer (TESTIMONY) | An answer, a Jira ticket, or a request that piles up |
| There is enough information to answer | 6. Write the answer, almost always from scratch | Michal Levi / Omer Ben-David / Noa Sharabi | Writing time: NO DATA | An answer that nobody can find again later |
| The answer is sent | 7. Close, or reopen when the answer was partial | The agent (Omer Ben-David / Noa Sharabi), the customer | The customer returns within 1–2 days (TESTIMONY); how often: NO DATA | A closed request, or a new start at step 1 |

**Where the process was cut:** the weekly report to Yael Cohen is a separate process. A date starts it, not a request; it covers a week, not one customer; and its reader is Yael. It is process B in the tables below.

**Missing for an accurate map:**

1. How long steps 3, 4 and 6 take. Nobody has timed them.
2. What happens to a fault after it reaches Itai Gross in Jira. Michal "no longer knows".
3. How many requests are reopened. The system has no reopen flag.

## Where the time goes

| Step | Work time | Wait time after it | Adds value or waste |
|---|---|---|---|
| 1. Intake | NO DATA | Until 8:15 the next morning, for anything that arrives after triage (inferred from TESTIMONY) | Waste: 35 of 100 are typed by hand (DATA) |
| 2. Triage | 45 min a day, 90 min on a Sunday (TESTIMONY) | "Within an hour" (TESTIMONY) | Waste: needed today, but the customer gains nothing |
| 3. Look for an earlier answer | NO DATA | NO DATA | Waste: three places to search |
| 4. Ask for details | NO DATA | 1–2 days (TESTIMONY) | Waste: the details could arrive with the request |
| 5. Hand off | NO DATA | Finance 2–3 days, up to a week; Engineering and Product NO DATA | Waste: waiting |
| 6. Write the answer | NO DATA | NO DATA | **Adds value** |
| 7. Close or reopen | NO DATA | 1–2 days until the customer returns (TESTIMONY) | Waste when reopened: rework |

- **Lead time:** cannot be computed, because work time is missing in six of seven steps. A lower bound for a pricing request with missing details is 1–2 days + 2–3 days = 3–5 days (TESTIMONY). One customer waited four days for an answer about an invoice (TESTIMONY: Yael Cohen, 4 August).
- **Share of time that adds value:** NO DATA. It needs the writing time of step 6 and the work times of the other steps.

| Waste signal | The evidence | Opportunity derived |
|---|---|---|
| Long waits between steps | TESTIMONY: 1–2 days for missing details, in "half the requests" | Flag missing details on arrival and draft the question to the customer |
| Long waits between steps | TESTIMONY: Finance 2–3 days, up to a week; Product does not answer | Track requests handed to other departments |
| The same information entered again and again | TESTIMONY: Noa Sharabi wrote the same answer "at least the fifth time" in a month because she could not find the last one | Search the answers the team already sent |
| Manual copying between tools | DATA: 35 of 100 requests are typed in by hand (phone 20, WhatsApp 15) | Bring WhatsApp messages in automatically; transcribe phone calls |
| Rework caused by an earlier error | TESTIMONY: 4 requests misclassified in one week; Daniel Azoulay started from zero three times, half an hour each | Suggest a category for each new request |
| Knowledge locked in one person | TESTIMONY: no weekly report went out while Michal Levi was away, "nobody else knows how to build it" | Prepare the weekly report automatically |

## Opportunities after screening

| # | Opportunity | Scope | Type of solution | Verdict | Test that decided |
|---|---|---|---|---|---|
| 1 | Weekly report | Pull the data, build the table and two charts, draft the summary | Script, with a language model for the summary only | Suitable | Repetitive: the same steps every Sunday |
| 2 | Missing details on arrival | Compare a request with a short list of required details and draft the question; an agent sends it | Form fix first, then text checking | Suitable with reservations | Volume: "half" is an impression, not a count |
| 3 | Search past answers | A search box over answers already sent. No generated answers | Search | Suitable with reservations | Volume: how often a search fails is NO DATA |
| 4 | Suggested category | Suggest a category that Michal Levi confirms. No automatic assignment | Text classification | Suitable with reservations | Rule-based: the procedure has 4 categories, the system 3 |
| 5 | WhatsApp intake | Copy messages from the business number into the system | Integration, not AI | Suitable with reservations | Volume: 15 of 100 requests (DATA) |
| 6 | Phone transcription | Record, transcribe and summarize calls | Bought, not built | Not suitable at this stage | Approval: a call cannot be checked in under a minute |
| 7 | Track handed-off requests | Alerts on requests waiting in other departments | None | **Removed** | Input: the system records no handoff, status or time |

**Removed: tracking handed-off requests.** An alert would show the wait without shortening it. The problem itself stays: it needs two decisions from Yael Cohen, an agreed answer time with Shira Edri in Finance and a named person who answers feature requests.

## Scoring

| Opportunity | Team or process | Business value 1–5 | Complexity 1–5 | Rough ROI | Priority |
|---|---|---|---|---|---|
| Weekly report | Michal Levi, process B | **3**<br>Rests on a weekly task described in two separate sources, and it removes a single point of failure. Not a 4: no customer waits less because of it | **3**<br>The input is structured and exists. Not a 2: the summary goes to a VP, where a wrong number is worse than no report | (4.33 reports × 2–2.5 h × $150) × 12 − [annual cost: NO DATA]<br>**At most $15,600–19,500 a year**, from 104–130 hours (TESTIMONY), before the annual cost. Does not depend on request volume | **1. Start** |
| Missing details on arrival | Omer Ben-David and Noa Sharabi, steps 1 and 4 | **4**<br>The only candidate still on the list that directly shortens a wait the customer feels: 1–2 days (TESTIMONY). Not a 5: "half" was said once and never counted | **3**<br>Required fields solve it only for the web form, 21 of 100 requests (DATA). The other channels need a text check and an agreed list of details | (33–250 × 50% × [time to chase: NO DATA] × $150) × 12 − [annual cost: NO DATA]<br>**NO DATA** for the total. Each minute saved per request is worth $510–3,750 a year, at 17–125 affected requests a month | **2. Start after a two-week count** |
| Search past answers | Omer Ben-David, Noa Sharabi and Michal Levi, step 3 | **3**<br>Rests on one documented failure (Noa Sharabi, 12 August) and Michal Levi's account of three search places. How often it happens is unknown | **2**<br>The answers exist and nothing is generated. Not a 1: some of them are in an old Gmail box | (33–250 × [share of failed searches: NO DATA] × [time saved: NO DATA] × $150) × 12 − [annual cost: NO DATA]<br>**NO DATA** for the total. Each minute saved is worth at most $990–7,500 a year, if every request gained from it | **3. Start after logging 20 searches** |
| Suggested category | Michal Levi, step 2 | **3**<br>Triage takes 45 minutes every day (TESTIMONY). Not a 4: she must still read each request to confirm it | **3**<br>The technique is well known, but the categories are disputed: 4 in the procedure, 3 in the system | ([working days: NO DATA] × 45 min × [share saved: NO DATA] × $150) × 12 − [annual cost: NO DATA]<br>**NO DATA** for the total. Each minute saved is worth $2.50 on every working day | **4. Blocked until the categories are agreed** |
| WhatsApp intake | Michal Levi, step 1 | **2**<br>Affects 15 of 100 requests (DATA). The main gain is that the number no longer depends on one person's phone | **2**<br>A standard connection. The hard part is moving the number off a private phone | (33–250 × 15% × [typing time: NO DATA] × $150) × 12 − [annual cost: NO DATA]<br>**NO DATA** for the total. Each minute saved per message is worth $150–1,140 a year, at 5–38 messages a month | **5. Maybe later** |
| Phone transcription | Michal Levi and Noa Sharabi, step 1 | **4**<br>The only channel where information is lost, not just delayed: "I no longer remember the exact details" (TESTIMONY) | **4**<br>Recording needs a legal check and customer consent, and nobody can verify a call in under a minute | (33–250 × 20% × [time saved: NO DATA] × $150) × 12 − [annual cost: NO DATA]<br>**NO DATA** for the total. Each minute saved per call is worth $210–1,500 a year, at 7–50 calls a month | **Pilot only, after the legal check** |
| Track handed-off requests (removed) | Finance, Product and Engineering, step 5 | **2**<br>Shows the wait but does not shorten it | **4**<br>The input does not exist: no handoff, status or time is recorded | Not calculated: there is no input to act on | **Removed.** Two decisions for Yael Cohen instead |

ROI uses an example hourly cost of $150 (TESTIMONY). The annual cost is unknown, so every amount is a saving before costs. The parameters and the changes made in review are in `assessment.md`.

## Impact against complexity

| Axis | Counts as high | Counts as low | The reasoning behind the midpoint call |
|---|---|---|---|
| Impact (business value) | 3 and above | 1–2 | A 3 was given only where a named person described the waste |
| Complexity | 4–5 | 3 and below | A 3 is a known technique with a decision to settle first. From 4 up, something other than engineering blocks it |

A 3 therefore leans towards starting. Starting wrongly costs a small pilot; avoiding wrongly leaves a documented waste in place.

| Quadrant | Opportunities (value / complexity) | Action |
|---|---|---|
| Quick wins: high impact, low complexity | Weekly report (3/3), Missing details on arrival (4/3), Search past answers (3/2), Suggested category (3/3) | **Start**, one at a time and in this order. Suggested category waits until the categories are agreed |
| Big bets: high impact, high complexity | Phone transcription (4/4) | **Plan as a pilot.** First check whether calls may be recorded, and count the real number of calls |
| Fill-ins: low impact, low complexity | WhatsApp intake (2/2) | **Maybe later**, when other integration work is open anyway |
| Avoid: low impact, high complexity | Track handed-off requests (2/4) | **Avoid consciously.** Drop the tool, and pass the waiting problem to Yael Cohen as two decisions |

The matrix confirms the removal: the opportunity taken off the list lands in "Avoid".

## Chosen opportunity: the weekly report

Missing details on arrival has the higher value score (4 against 3), yet the weekly report goes first. The reason is the baseline:

| Opportunity | Baseline available | Enough to start? |
|---|---|---|
| Weekly report | 2–2.5 hours a week and one person who can do it, both TESTIMONY; the two hours appear in two sources | Yes |
| Missing details on arrival | "Half", said once; the time to chase is NO DATA | Not yet: count for two weeks first |
| Search past answers | How often a search fails is NO DATA | Not yet: log 20 searches first |
| Suggested category | 45 min a day (TESTIMONY); the share that could be saved is NO DATA | No: the categories come first |

The weekly report also depends on neither the disputed volume nor the doubtful file. Its limit is just as clear: it frees Michal Levi's time but does not shorten any customer's wait.

<table>
<thead>
<tr><th colspan="2">Before</th><th colspan="3">After</th></tr>
<tr><th>Step</th><th>Who does it</th><th>Step</th><th>What the AI does</th><th>Approving person</th></tr>
</thead>
<tbody>
<tr><td>Export a CSV from the system</td><td>Michal Levi</td><td>Pull the week's requests</td><td>Pulls a fixed date range and shows the row count</td><td>Michal Levi, support team lead, confirms the count against the system</td></tr>
<tr><td>Build a pivot table in Excel</td><td>Michal Levi</td><td>Build the summary table</td><td>Counts by category, channel and day, next to the previous week</td><td>Michal Levi, support team lead, approves the numbers</td></tr>
<tr><td>Prepare two charts</td><td>Michal Levi</td><td>Draw the two charts</td><td>Draws them from the approved table</td><td>Michal Levi, support team lead, approves the charts</td></tr>
<tr><td>Write the summary for Yael</td><td>Michal Levi</td><td>Draft the summary</td><td>Drafts 3–5 sentences, each naming the number it rests on</td><td>Michal Levi, support team lead, edits and approves the text</td></tr>
<tr><td>No check today</td><td>Nobody</td><td>Unusual number or incomplete export: the report is held</td><td>Stops, marks the number and does not continue</td><td>Michal Levi, support team lead, decides; when she is away, Omer Ben-David, support agent</td></tr>
<tr><td>No check today</td><td>Nobody</td><td>Sentence without a supporting number: left out</td><td>Removes it from the draft and lists it separately</td><td>Michal Levi, support team lead, decides whether it returns</td></tr>
<tr><td>Send the report by email</td><td>Michal Levi</td><td>Send the report</td><td>Prepares the email and never sends it</td><td>Michal Levi, support team lead, presses send</td></tr>
<tr><td>Michal is away: no report goes out</td><td>Nobody</td><td>Michal is away: the report still goes out</td><td>Prepares the table, charts and draft as usual</td><td>Omer Ben-David, support agent, approves the numbers and sends, with a note that Michal has not reviewed the text</td></tr>
<tr><td>Michal and Omer are away: no report goes out</td><td>Nobody</td><td>Michal and Omer are away: the report waits</td><td>Holds the draft and tells Yael it has not been reviewed</td><td>Yael Cohen, VP Customer Success, opens and approves it herself</td></tr>
</tbody>
</table>

**Finding: one step depends on one person.** Today only Michal Levi can build the report, so none went out while she was away (TESTIMONY, 16 August). In the new flow every step has a stand-in. Omer Ben-David as stand-in is a proposal that Michal Levi and Yael Cohen still need to accept.

## KPIs

| KPI | Baseline | Source of the baseline | Target | Why this target |
|---|---|---|---|---|
| Michal Levi's time on the weekly report | 120 min a week | TESTIMONY: the lower end of "two hours, sometimes two and a half". Not measured | 30 min a week | An assumption: checking one table and two charts and editing 3–5 sentences. Saves (120 − 30) × 52 ÷ 60 = 78 hours a year, or $11,700 at $150 an hour |
| People who can get the report out | 1 | TESTIMONY: "nobody else knows how to build it", supported by the missed report | 2 | Michal Levi and Omer Ben-David. Proven when Omer has sent one report without help |

Before anything is built, Michal Levi times the report on three Sundays. That turns the first baseline from testimony into data. Two other KPIs were rejected because the system cannot measure them: time to first response (no timestamps) and the share of repeated requests (repeats are not tagged).

## What stays open

| What is missing | What it blocks | How to get it |
|---|---|---|
| Where `customers.csv` comes from | Every percentage taken from the file | Ask Michal Levi how the export was made |
| The real monthly volume (33 to 250) | ROI of four opportunities | Count one full calendar month in the system |
| Build and maintenance cost, and the real hourly cost ($150 is an example) | The net ROI, for every row | Yael Cohen, with a quote or estimate |
| How many requests lack details, and the time to chase them | The start of the second opportunity | Omer Ben-David and Noa Sharabi count for two weeks |
| How often a search for an earlier answer fails | The start of the third opportunity | Omer Ben-David and Noa Sharabi log 20 searches |
| Three categories or four | The suggested category | A decision by Michal Levi and Yael Cohen |
| Omer Ben-David as stand-in for the report | The second KPI | A decision by Michal Levi and Yael Cohen |

## State of the traps

| The trap | State | Detail |
|---|---|---|
| Mapping the ideal process instead of the real one | Avoided | The map follows what the team describes, including the private phone and the outdated document. The procedure is used only for comparison |
| Scoring by gut feel | Reduced, not solved | Every score has a reason, but most reasons rest on testimony and nothing has been timed |
| Automating a broken process | Open for one item | Suggested category waits for agreed categories. Missing details starts with a form fix, before any AI |
| Forgetting the people | Handled in the design, not yet agreed | Every AI output has a named approver and the AI never sends. The stand-in still has to accept the role |
