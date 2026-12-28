# Phased rollout plan: customer requests at Tandem

Built from `opportunity-assessment.md`. Priorities and scores are taken from it unchanged. Three details come from its companion files, `assessment.md` and `workflow-design.md`, and are named where used.

## Summary

1. Phase 0 builds nothing. It measures the baselines and closes the open decisions.
2. Phase 1 is the weekly report. It starts when the report has been timed on three Sundays and its stand-in is decided.
3. Phases 2 and 3 (missing details, search) each wait for a count by Omer Ben-David and Noa Sharabi.
4. Phases 4 to 6 (suggested category, WhatsApp, phone) each wait for a decision. For WhatsApp and phone, the assessment does not say who makes it.
5. The duration and cost of every phase are "no data". The questions for Evgeny are at the end.

Marks: **DATA** is counted from `customers.csv`, **TESTIMONY** was said by someone, **no data** means no source gives it. **Proposed** marks what this plan adds and the assessment does not say.

## The phases at a glance

| Phase | Opportunity | Priority in the assessment | What it waits for |
|---|---|---|---|
| 0 | None: baseline and decisions | Not ranked | Nothing |
| 1 | Weekly report | 1. Start | The Phase 0 exit gate |
| 2 | Missing details on arrival | 2. Start after a two-week count | The count |
| 3 | Search past answers | 3. Start after logging 20 searches | The log |
| 4 | Suggested category | 4. Blocked until the categories are agreed | The decision on categories |
| 5 | WhatsApp intake | 5. Maybe later | Other integration work, and a decision to move the number |
| 6 | Phone transcription | Pilot only, after the legal check | The legal check |
| None | Track handed-off requests | Removed | Not built. Two decisions for Yael Cohen instead |

- **Order:** the phases run one at a time, in this order. Phone transcription has no priority number, so it stays where the scoring table lists it, after WhatsApp intake.
- **Blocked phases (proposed):** a phase that is still blocked does not hold up the next one that is ready.
- **Owners (proposed):** Michal Levi owns every phase, because the assessment names her as process owner. It does not name an owner for each opportunity.
- **Builder:** no data. The assessment does not say who builds anything.

## Phase 0: baseline and decisions

| | |
|---|---|
| **Goal** | Replace testimony with measurements, and close the decisions that later phases wait for |
| **What gets built** | Nothing |
| **Owner** | Michal Levi, support team lead. Each item below has its own owner |
| **Before it starts** | Michal Levi, Omer Ben-David and Noa Sharabi agree to record their times and counts (proposed) |
| **Exit gate** | The report is timed on 3 of 3 Sundays, **and** Michal Levi and Yael Cohen have decided whether Omer Ben-David is the stand-in |

The gate holds only what Phase 1 needs. Every other item starts now and must be finished before the phase it unlocks.

**Measure**

| What | Who | Needed for |
|---|---|---|
| Time spent on the weekly report, on three Sundays | Michal Levi | Phase 1 |
| Requests that arrive without the needed details, and the time to chase them, for two weeks | Omer Ben-David and Noa Sharabi | Phase 2 |
| 20 searches for an earlier answer: how many fail, and how long each takes | Omer Ben-David and Noa Sharabi | Phase 3 |
| Daily triage time, today 45 min and 90 min on a Sunday (TESTIMONY), and wrong categories per week (proposed) | Michal Levi | Phase 4 |
| Time to type in a WhatsApp message or a phone call, during the same two weeks (`assessment.md`; adding Michal Levi is proposed, because the number is on her phone) | Omer Ben-David, Noa Sharabi and Michal Levi | Phases 5 and 6 |
| All requests in one full calendar month, with phone calls counted separately | Michal Levi (`assessment.md`) | ROI of phases 2, 3, 5 and 6; the size of the Phase 6 pilot |

**Decide or find out**

| What | Who | Needed for |
|---|---|---|
| Is Omer Ben-David the stand-in for the report? | Michal Levi and Yael Cohen | Phase 1 |
| Three categories or four? | Michal Levi and Yael Cohen | Phase 4. Best closed early: the weekly report also counts by category |
| Where does `customers.csv` come from? | Michal Levi | Every percentage taken from the file |
| Build and maintenance cost, and the real hourly cost | Yael Cohen, with a quote or estimate | Net ROI of every phase |
| An agreed answer time with Finance | Yael Cohen, with Shira Edri | No phase. It addresses the waiting that the removed opportunity would only have shown |
| A named person who answers feature requests | Yael Cohen | No phase, for the same reason |

## Phase 1: weekly report

| | |
|---|---|
| **Goal** | Cut Michal Levi's time on the report from 120 min a week (TESTIMONY) to 30, and raise the number of people who can send it from 1 (TESTIMONY) to 2 |
| **What gets built** | A script that pulls the week's requests, builds the table and draws two charts. A language model drafts a summary of 3–5 sentences. The report is held when a number looks wrong, and it is never sent automatically |
| **Owner** | Michal Levi, support team lead. She approves the numbers, charts and text, and presses send |
| **Before it starts** | The Phase 0 exit gate is met. Michal Levi has supplied a past report to copy the structure from (`workflow-design.md`) |
| **Exit gate** | 30 min a week or less, timed on three Sundays like the baseline (the three Sundays are proposed), **and** 1 report sent by the stand-in without help |

If Michal Levi and Yael Cohen decide against Omer Ben-David, they need to name someone else. Without a stand-in the second half of the gate cannot be met.

## Phase 2: missing details on arrival

| | |
|---|---|
| **Goal** | Fewer requests that wait 1–2 days (TESTIMONY) because a screenshot, account ID or version is missing |
| **What gets built** | First, required fields in the web form, which carries 21 of 100 requests (DATA). Then a text check for the other channels that drafts the question to the customer. An agent sends it |
| **Owner** | Michal Levi, support team lead (proposed). Omer Ben-David or Noa Sharabi approves and sends each question |
| **Before it starts** | Phase 1 has passed its gate. The two-week count is finished. Michal Levi has agreed the list of required details and set a target from the count (proposed) |
| **Exit gate** | Decision by Michal Levi: keep, change or stop. It rests on a second two-week count of requests with missing details, compared with the first (proposed). Target: no data until the first count is in |

## Phase 3: search past answers

| | |
|---|---|
| **Goal** | Agents find an answer the team has already sent, instead of writing it again |
| **What gets built** | One search box over the answers already sent, including those in the old Gmail box. It generates no answers |
| **Owner** | Michal Levi, support team lead (proposed). Omer Ben-David and Noa Sharabi use it and log the searches |
| **Before it starts** | Phase 2 has passed its gate. The 20 searches are logged. Michal Levi has set a target from the log (proposed) |
| **Exit gate** | Decision by Michal Levi: keep, change or stop. It rests on failed searches out of 20, logged again and compared with the first 20 (proposed). Target: no data until the first log is in |

## Phase 4: suggested category

**Blocked by:** the choice between the 4 categories in the procedure and the 3 in the system. **Decision owners:** Michal Levi and Yael Cohen.

| | |
|---|---|
| **Goal** | Less triage time and fewer wrong categories: 4 in one week (TESTIMONY) |
| **What gets built** | A suggested category for each new request. Michal Levi confirms it, and nothing is assigned automatically |
| **Owner** | Michal Levi, support team lead. Omer Ben-David or Noa Sharabi confirms when she is away |
| **Before it starts** | The categories are decided, and the system and the procedure use the same list. Triage time has been measured. Phase 3 has passed its gate |
| **Exit gate** | Decision by Michal Levi: keep, change or stop. It rests on triage minutes a day and wrong categories a week, compared with Phase 0 (proposed). Target: no data |

## Phase 5: WhatsApp intake

**Blocked by:** two things. Other integration work has to be open anyway, and the business number has to move off Michal Levi's private phone. **Decision owner:** no data for either.

| | |
|---|---|
| **Goal** | WhatsApp requests, 15 of 100 (DATA), reach the system without typing, and the number no longer depends on one person's phone |
| **What gets built** | A connection that copies messages from the business number into the system. This is integration, not AI |
| **Owner** | Michal Levi, support team lead (proposed) |
| **Before it starts** | Both decisions above are made. The time to type in a message is measured |
| **Exit gate** | 0 WhatsApp messages typed in by hand, **and** the number is off the private phone (proposed). Counting period: no data |

## Phase 6: phone transcription, pilot only

**Blocked by:** the legal check on whether calls may be recorded, and how customers give consent. **Decision owner:** no data. A "no" ends this phase before anything is bought.

| | |
|---|---|
| **Goal** | Find out whether transcription stops details being lost on phone calls, 20 of 100 requests (DATA) |
| **What gets built** | A pilot with a bought tool that records, transcribes and summarizes calls. Nothing is developed in-house |
| **Owner** | Michal Levi, support team lead (proposed). Whoever took the call, Michal Levi or Noa Sharabi, approves its summary |
| **Before it starts** | The legal check allows recording, and the consent step is agreed. The real number of calls is counted. The pilot's size is set: no data today |
| **Exit gate** | Decision by Yael Cohen: buy or stop. It rests on whether a person can check a call summary in under 1 minute, the test this opportunity failed in screening (proposed) |

## Who has to unblock what

| Blocked opportunity | The dependency | Who owns it |
|---|---|---|
| Missing details on arrival | A two-week count | Omer Ben-David and Noa Sharabi |
| Search past answers | A log of 20 searches | Omer Ben-David and Noa Sharabi |
| Suggested category | Three categories or four | Michal Levi and Yael Cohen |
| WhatsApp intake | Other integration work is open | **no data** |
| WhatsApp intake | Moving the number off the private phone | **no data** |
| Phone transcription | Legal check and customer consent | **no data** |

## Durations and costs

| Phase | Duration | Cost |
|---|---|---|
| 0 | no data for the whole phase. Known parts: three Sundays, a two-week count, one full calendar month | no data |
| 1 to 6 | no data | no data |

The only money figure in the assessment is a saving, not a cost: the weekly report is worth at most $15,600–19,500 a year (TESTIMONY, at an example $150 an hour), before its annual cost.

## Questions for Evgeny

| # | Question | What it affects |
|---|---|---|
| 1 | Who owns the legal check on recording calls? | Phase 6 cannot start |
| 2 | Who decides to move the WhatsApp number, and who decides when integration work opens? | Phase 5 cannot start |
| 3 | Who builds each phase: Tandem's own Engineering, or someone outside? | Every duration and cost |
| 4 | How long may each phase take? Is there a deadline, such as the decision on a fifth hire? | All durations |
| 5 | What are the build and maintenance costs, and the real hourly cost? Must Phase 1 wait for its cost? Today it does not, because the assessment ties cost only to net ROI | All costs, and possibly the Phase 0 gate |
| 6 | Should Michal Levi own all the phases? The assessment already found that the weekly report depends on her alone | The owner of phases 2 to 6 |
| 7 | If Michal Levi and Yael Cohen disagree on the categories or the stand-in, who has the final say? | Phases 1 and 4 |
