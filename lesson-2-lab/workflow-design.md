# Priorities and workflow design

Scores come from `assessment.md`. Marks: DATA, TESTIMONY, NO DATA.

## Impact against complexity

**Placement rule, set before placing anything:**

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

## Leading opportunity: the weekly report

Missing details on arrival has the higher value score (4 against 3), yet the weekly report goes first. The reason is the baseline:

| Opportunity | Baseline available | Enough to start? |
|---|---|---|
| Weekly report | 2–2.5 hours a week and one person who can do it, both TESTIMONY; the two hours appear in two sources | Yes |
| Missing details on arrival | "Half", said once; the time to chase is NO DATA | Not yet: count for two weeks first |
| Search past answers | How often a search fails is NO DATA | Not yet: log 20 searches first |
| Suggested category | 45 min a day (TESTIMONY); the share that could be saved is NO DATA | No: the categories come first |

The weekly report also depends on neither the disputed volume nor the doubtful file. Its limit is just as clear: it frees Michal Levi's time but does not shorten any customer's wait.

## Workflow, before and after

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

## Still missing

- A measured baseline for the weekly report: Michal Levi, timing three Sundays
- Agreement that Omer Ben-David is the stand-in: Michal Levi and Yael Cohen
- A past weekly report to copy the structure from: Michal Levi
- Build and maintenance cost: Yael Cohen, from a quote or an estimate
