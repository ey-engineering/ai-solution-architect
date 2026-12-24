# AI opportunity assessment: scoring

Process: handling a customer request at Tandem, plus the weekly report (process B). Marks: **DATA** is counted from `customers.csv`, **TESTIMONY** was said by someone, **NO DATA** means no source gives the number.

## Calculation parameters

| Parameter | Value | Source |
|---|---|---|
| Hourly cost | $150, or $2.50 a minute | TESTIMONY: an example figure given by Evgeny on 24 December 2026, not a real Tandem cost |
| Monthly volume | 33 to 250 | DATA: 100 requests in 90 days = 33.3 per 30 days. TESTIMONY: 120 (procedure), about 200 at the peak, over 250 last month. Not reconciled |
| Time to prepare the weekly report | 2–2.5 hours a week | TESTIMONY: Michal Levi, in the interview; "two more hours every Sunday" in her email of 4 August |
| Daily triage | 45 min, 90 min on a Sunday | TESTIMONY: Michal Levi |
| Requests arriving without details | "half" | TESTIMONY: Michal Levi, said once |
| Time to chase missing details, to search for an answer, to type in a request | NO DATA | Nobody has timed them |
| Annual build and maintenance cost | NO DATA | No quote or estimate exists |

**Formula:** rough ROI = (monthly volume × time saved per action × hourly cost) × 12 − annual build and maintenance cost. The × 12 turns the monthly saving into a yearly one, so both sides use the same unit.

## Scoring table

Scores as they stand after the review below.

| Opportunity | Team or process | Business value 1–5 | Complexity 1–5 | Rough ROI | Priority |
|---|---|---|---|---|---|
| Weekly report | Michal Levi, process B | **3**<br>Rests on a weekly task described in two separate sources, and it removes a single point of failure. Not a 4: no customer waits less because of it | **3**<br>The input is structured and exists. Not a 2: the summary goes to a VP, where a wrong number is worse than no report | (4.33 reports × 2–2.5 h × $150) × 12 − [annual cost: NO DATA]<br>**At most $15,600–19,500 a year**, from 104–130 hours (TESTIMONY), before the annual cost. Does not depend on request volume | **1. Start** |
| Missing details on arrival | Omer Ben-David and Noa Sharabi, steps 1 and 4 | **4**<br>The only candidate still on the list that directly shortens a wait the customer feels: 1–2 days (TESTIMONY). Not a 5: "half" was said once and never counted | **3**<br>Required fields solve it only for the web form, 21 of 100 requests (DATA). The other channels need a text check and an agreed list of details | (33–250 × 50% × [time to chase: NO DATA] × $150) × 12 − [annual cost: NO DATA]<br>**NO DATA** for the total. Each minute saved per request is worth $510–3,750 a year, at 17–125 affected requests a month | **2. Start after a two-week count** |
| Search past answers | Omer Ben-David, Noa Sharabi and Michal Levi, step 3 | **3**<br>Rests on one documented failure (Noa Sharabi, 12 August) and Michal Levi's account of three search places. How often it happens is unknown | **2**<br>The answers exist and nothing is generated. Not a 1: some of them are in an old Gmail box | (33–250 × [share of failed searches: NO DATA] × [time saved: NO DATA] × $150) × 12 − [annual cost: NO DATA]<br>**NO DATA** for the total. Each minute saved is worth at most $990–7,500 a year, if every request gained from it | **3. Start after logging 20 searches** |
| Suggested category | Michal Levi, step 2 | **3**<br>Triage takes 45 minutes every day (TESTIMONY). Not a 4: she must still read each request to confirm it | **3**<br>The technique is well known, but the categories are disputed: 4 in the procedure, 3 in the system | ([working days: NO DATA] × 45 min × [share saved: NO DATA] × $150) × 12 − [annual cost: NO DATA]<br>**NO DATA** for the total. Each minute saved is worth $2.50 on every working day | **4. Blocked until the categories are agreed** |
| WhatsApp intake | Michal Levi, step 1 | **2**<br>Affects 15 of 100 requests (DATA). The main gain is that the number no longer depends on one person's phone | **2**<br>A standard connection. The hard part is moving the number off a private phone | (33–250 × 15% × [typing time: NO DATA] × $150) × 12 − [annual cost: NO DATA]<br>**NO DATA** for the total. Each minute saved per message is worth $150–1,140 a year, at 5–38 messages a month | **5. Maybe later** |
| Phone transcription | Michal Levi and Noa Sharabi, step 1 | **4**<br>The only channel where information is lost, not just delayed: "I no longer remember the exact details" (TESTIMONY) | **4**<br>Recording needs a legal check and customer consent, and nobody can verify a call in under a minute | (33–250 × 20% × [time saved: NO DATA] × $150) × 12 − [annual cost: NO DATA]<br>**NO DATA** for the total. Each minute saved per call is worth $210–1,500 a year, at 7–50 calls a month | **Pilot only, after the legal check** |
| Track handed-off requests (removed) | Finance, Product and Engineering, step 5 | **2**<br>Shows the wait but does not shorten it | **4**<br>The input does not exist: no handoff, status or time is recorded | Not calculated: there is no input to act on | **Removed.** Two decisions for Yael Cohen instead |

## What the review changed

The first version was challenged from the position of a manager who opposes the project. This is what changed:

| Opportunity | Value and complexity before | After | What the challenge found |
|---|---|---|---|
| Search past answers | 4 and 4 | 3 and 2 | The first scope detected repeated questions and suggested an answer. Its value rested on "34 of 100 repeat", but only 17 of those requests come after an earlier twin, and the file may not be a real export. Narrowed to a search box, which needs no repeat figure |
| Missing details on arrival | 4 and 2 | 4 and 3 | Required fields looked like the whole solution, but they reach only the web form: 21 of 100 requests (DATA) |
| Weekly report | 3 and 2 | 3 and 3 | The arithmetic is easy; a summary for a VP is not. The saving is now shown as a ceiling |
| Suggested category | 4 and 2 | 3 and 3 | Confirming still means reading, so the 45 minutes cannot disappear. The categories are not agreed |
| WhatsApp intake | 3 and 2 | 2 and 2 | The volume is small and the typing time was never measured |
| Phone transcription | 4 and 3 | 4 and 4 | Buying a tool solves neither consent nor checking |

**Three questions that would sharpen the scores:**

1. Where does `customers.csv` come from: is it a full export, a selection or a constructed file?
2. How many requests arrived in one full calendar month, counted in the system?
3. In two ordinary weeks, how many requests arrive without the details needed, and how long does chasing them take?

## Still missing

- The real hourly cost, and the annual build and maintenance cost: Yael Cohen
- The real monthly volume and the origin of the file: Michal Levi
- Time to chase details, to search and to type in a request: Omer Ben-David and Noa Sharabi, by timing two weeks of work
- The agreed list of categories: Michal Levi and Yael Cohen
