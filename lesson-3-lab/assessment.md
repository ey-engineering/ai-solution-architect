# AI opportunity assessment: customer support

Sources: the brief and the interviews in `process-notes.md`. The interviews are simulated. Marks: **TESTIMONY** was said by someone and not measured, **ASSUMPTION** is our own decision, **NO DATA** means no source gives it. **A1** to **A13** are the numbered answers in the interview table of `process-notes.md`.

## Stage 2. Map: the process as it really happens

![Customer Support Process Today](diagrams/customer-support-process-today.diagram.png)

*Figure: Customer Support Process Today. Source: [customer-support-process-today.diagram.drawio](diagrams/customer-support-process-today.diagram.drawio)*

The process starts when a customer writes and ends when the request is closed. Everything in the table is TESTIMONY, unless it is marked otherwise.

| Trigger | Step | Actor | Handoff or wait | Output |
|---|---|---|---|---|
| A customer writes by email, chat, web form or Telegram (ASSUMPTION) | 1. Receive. An automatic message confirms the request (A5). A Telegram question can arrive as five messages, with no account linked (A11) | The support platform | **Wait:** until an agent opens it. About 150 requests are waiting at nine in the morning (A5) | A request in the queue |
| An agent opens the request | 2. Sort. Decide the topic and the urgency, with no shared rule (A6) | One of the 25 support agents (ASSUMPTION), such as Sofia Marin | None. The same agent usually continues (ASSUMPTION; Sofia Marin did so in A8) | A topic and an urgency, sometimes wrong: a payment failure waited five hours as a general question (A6) |
| The topic is known | 3. Search the help center, the internal wiki, the billing system and old requests. If nothing is found, ask in the team chat (A9) | Support agent | **Wait:** for an answer in the team chat. How long: NO DATA | The facts for an answer, or none |
| The account or other details are missing | 4. Ask the customer, for example for the email address behind a Telegram message (A11) | Support agent, then the customer | **Wait:** for the customer. How long, and how often: NO DATA | The missing details, or a request that stalls |
| The agent cannot find or decide the answer | 5. Pass it to a specialist, often without saying what was already tried. The specialist starts again (A12) | Support agent, then one of six specialists (A13), such as Viktor Hale | **Handoff and wait:** about a day, because product problems come first (A5, A13) | A specialist's answer or decision |
| There is enough information | 6. Write the reply, usually from the beginning, even for a repeated question (A10) | Support agent | None | A reply to the customer |
| The reply is sent | 7. Update the record and close (A8) | Support agent | **Return:** about one in ten customers comes back, and nobody counts it (A7) | A closed request, or a new start at step 1 |

### What the map shows

- **The official picture and the real one differ.** Laura Bennett says a first reply takes about four hours, from the dashboard (TESTIMONY, A2). Adam Novak says about six, because the dashboard counts the automatic message (TESTIMONY, A5).
- **Requests wait in four places:** before sorting (A5), in the team chat (A9), for the customer (A11) and for the specialist (A13).
- **Two steps start from zero every time:** the specialist's search in step 5 (A12) and the reply in step 6 (A10).
- **Nobody owns two things:** the rule for what is urgent (A6), and the count of customers who come back (A7).

### Where we drew the line

Fixing product problems is outside this map, although it delays the specialists (A13). Reporting to management is outside it too, because a date starts it and not a request.

## Stage 3. Measure: where the time goes

Nobody has measured this process, so there is no DATA. The times are TESTIMONY, and every calculation is only as good as its inputs.

### Work time and wait time

| Step | Work time | Wait time after it | Adds value or waste |
|---|---|---|---|
| 1. Receive | None | Until an agent opens it. A first reply takes about 6 hours in total (A5) | Waste: waiting |
| 2. Sort | 2 min (A8) | None | Waste: needed today, but the customer gains nothing |
| 3. Search | 4 min (A8) | In the team chat: NO DATA | Waste: the answer often exists already (A10) |
| 4. Ask the customer | NO DATA | For the customer: NO DATA | Waste: the details could arrive with the request |
| 5. Pass to a specialist | NO DATA | About a day (A13) | Waste: waiting, and starting again (A12) |
| 6. Write the reply | 4 min (A8) | None | **Adds value** |
| 7. Update and close | 2 min (A8) | Until the customer returns: NO DATA | Waste when the request comes back |

The work times in the table are for one normal request, 12 minutes in total. A complicated one takes 20 minutes or more (A8). To get an average for all requests, we assume that the 40–50% repeated questions (A10) take 12 minutes and all the others take 20 (ASSUMPTION):

- At 40% repeats: 40% × 12 + 60% × 20 = **16.8 minutes**
- At 50% repeats: 50% × 12 + 50% × 20 = **16 minutes**

### What the numbers say

| Question | Calculation | Result |
|---|---|---|
| How much work is it? | 12,000 requests (ASSUMPTION) × 16–16.8 min ÷ 60 | 3,200–3,360 hours a month |
| What does it cost? | 3,200–3,360 hours × $50 (ASSUMPTION) | $160,000–168,000 a month |
| How much is that for each agent? | 3,200–3,360 hours ÷ 25 agents (ASSUMPTION) | 128–134 hours a month |
| How busy are the agents with requests? | 128–134 hours ÷ (22 days × 8 hours = 176 hours, ASSUMPTION) | 73–76% |
| How busy would they be if requests grew by a third again? | 73–76% × 4/3 | 97–102%, with no time left for breaks, meetings or training |
| How much of the wait for a first reply helps the customer? | 4 min of writing (A8) ÷ (6 hours (A5) × 60 = 360 min) | About 1% |
| How much time goes into writing answers that already exist? | 12,000 × 40–50% (A10) × 4 min (A8) ÷ 60 | 320–400 hours, or $16,000–20,000 a month |
| What do returning requests cost? | 12,000 × 10% (A7) × 16–16.8 min ÷ 60 | 320–336 hours, or $16,000–16,800 a month |
| How many requests reach a specialist? | 100 a day (A13) × 22 working days (ASSUMPTION) ÷ 12,000 | 2,200 a month, about 18% |

**The main finding:** customers wait because requests stand still, not because the work is long. A normal request needs 12 minutes of work, but the first reply takes about six hours, and about a day more when a specialist is needed. Part of the six hours is the night, when requests pile up (A5). How much: NO DATA.

**The second finding:** the team is nearly full. It handles today's volume, but another year of the same growth would fill all of its working time.

### Waste signals

| Waste signal | The evidence | Opportunity derived |
|---|---|---|
| Long waits between steps | 150 requests waiting at nine (A5). A payment failure waited five hours (A6) | Suggest the topic and urgency as soon as a request arrives |
| Long waits between steps | About a day for a specialist (A13), and nobody sees how long a case sat there (A7) | Track the waiting time, and warn when it is too long |
| The same information entered again and again | 4 or 5 out of 10 are repeats, written again each time (A10) | Draft the reply from an earlier answer. Answer simple repeats automatically |
| Manual copying between tools | Four places to search for one answer (A9). Telegram accounts are not linked (A11) | Search all sources at once. Ask for the account when the request arrives |
| Rework caused by an earlier error | The specialist starts again, and a third of cases lack the account number (A12). One in ten customers returns (A7) | Summarize the case for the specialist, with what was tried |
| Knowledge locked in one person | If nothing is found, the agent asks in the team chat (A9). Half of the wiki is not trusted (A9) | Give the wiki an owner, and add each new answer to it |

### Warning before scoring: parts of the process are broken

Adding AI to these three would only make the problem faster. They need a decision first:

1. **There is no shared rule for what is urgent** (A6). An AI has nothing to learn from until the team agrees on one.
2. **Half of the wiki is not trusted** (A9). An AI that searches it would repeat old answers.
3. **Nobody records why a request is late** (A7). Without that, no improvement can be proven.

## Stage 4. Score: value and complexity

### The list after screening

Every opportunity comes from the waste table in stage 3, except number 8. We added number 8 because the brief asks where AI should be limited.

| # | Opportunity | Scope | Type of solution |
|---|---|---|---|
| 1 | Find the answer and draft the reply | Steps 3 and 6. AI searches all four sources and writes a draft with links to them. The agent checks and sends it | AI assists a person |
| 2 | Suggest the topic and urgency | Step 2. AI suggests, the agent confirms or changes it | AI assists a person |
| 3 | Answer simple repeats automatically | Steps 2 to 7, only for "how do I" questions with a checked article. No agent reads the reply before it is sent | AI acts alone |
| 4 | Ask for missing details on arrival | Steps 1 and 4. Required fields in the web form, a question in Telegram and chat, a link to the account | Traditional automation |
| 5 | Summarize the case for the specialist | Step 5. AI writes what the customer needs, the account and what was tried. The agent checks it | AI assists a person |
| 6 | Track the waiting time and warn | All steps. Timestamps, the reason for a delay, a warning when a request waits too long | Traditional automation |
| 7 | Give the wiki an owner (not scored) | Step 3. A person checks the articles and keeps them correct | People. A condition for 1 and 3, not an AI opportunity |
| 8 | Let AI decide refunds and close accounts (removed) | Steps 5 and 7 | AI agent that takes actions |

### Calculation parameters

| Parameter | Value | Source |
|---|---|---|
| Hourly cost | $50 | ASSUMPTION, Evgeny. Used for specialists too |
| Monthly volume | 12,000 requests | ASSUMPTION, Evgeny |
| Repeated questions | 40–50% | TESTIMONY (A10), from one agent |
| Average time per request | 16–16.8 min | Calculated in stage 3 from A8 and A10 |
| Time to sort, search and write | 2, 4 and 4 min | TESTIMONY (A8), from one request |
| Cases that reach a specialist | 2,200 a month | 100 a day (TESTIMONY, A13) × 22 days (ASSUMPTION) |
| Time saved by a draft (1) | 4 of the 8 min of searching and writing, only on repeated questions | ASSUMPTION. The agent still has to read and check |
| Time saved by a suggested topic (2) | 0.5 of the 2 min | ASSUMPTION. The agent still has to read the request |
| Simple repeats that need no agent (3) | 1 in 4 repeated questions, 12 min each | ASSUMPTION |
| Time saved by a case summary (5) | 4 min | ASSUMPTION: the specialist no longer repeats the agent's search (A8, A12) |
| Annual build and running cost | NO DATA | No quote exists |

**Formula:** rough ROI = (monthly volume × time saved × hourly cost) × 12 − annual build and running cost.

The cost is unknown, so each result is the saving **before** cost. It is also the break-even point: the opportunity pays back only if it costs less than that in a year.

### How we give the scores

Every score follows this scale, so that it does not rest on feeling. The scale itself is an ASSUMPTION.

| Score | Business value | Complexity |
|---|---|---|
| 1 | Frees no time and changes nothing for the customer | A setting in the support platform |
| 2 | Frees less than 100 hours a month, or only makes a problem visible | One main system, and a person checks the result easily |
| 3 | Frees 100–199 hours a month, or shortens a wait the customer feels | Several systems, or the team must first agree on a rule |
| 4 | Frees 200–300 hours a month | The result reaches the customer without a person checking it |
| 5 | Frees more than 300 hours a month | AI changes money or accounts without a person |

### Scoring table

| Opportunity | Team or process | Business value 1–5 | Complexity 1–5 | Rough ROI | Priority |
|---|---|---|---|---|---|
| 1. Find the answer and draft the reply | Support agents, steps 3 and 6 | **5**<br>Frees 320–400 hours a month in the two longest steps (A8) | **3**<br>Four sources to connect (A9), and the wiki must be checked first | (12,000 × 40–50% × 4 min ÷ 60 × $50) × 12 − [cost: NO DATA]<br>**$192,000–240,000 a year** before cost | **1. Start**, with checked articles only |
| 5. Summarize the case for the specialist | Agents and specialists, step 5 | **3**<br>Frees about 147 hours a month and stops the specialist from starting again (A12) | **2**<br>Uses the text already in the request, and an expert reads it | (2,200 × 4 min ÷ 60 × $50) × 12 − [cost: NO DATA]<br>**About $88,000 a year** before cost | **2. Next** |
| 2. Suggest the topic and urgency | Support agents, step 2 | **3**<br>Frees 100 hours a month, and urgent requests stop waiting in the general queue (A6) | **3**<br>The team must first agree on what is urgent (A6) | (12,000 × 0.5 min ÷ 60 × $50) × 12 − [cost: NO DATA]<br>**$60,000 a year** before cost | **3. After the urgency rule** |
| 4. Ask for missing details on arrival | Customers and agents, steps 1 and 4 | **3**<br>Removes a wait the customer feels (A11). The hours are unknown | **3**<br>Four channels, and Telegram must be linked to accounts (A11) | (12,000 × [share: NO DATA] × [time: NO DATA] × $50) × 12 − [cost: NO DATA]<br>**NO DATA.** Each minute saved on 10% of requests is worth $12,000 a year | **4. After a two-week count** |
| 3. Answer simple repeats automatically | Customers, steps 2 to 7 | **4**<br>Frees 240–300 hours a month, and the customer gets an answer in minutes | **4**<br>Nobody checks the reply, and a confident wrong answer is what Laura Bennett fears most (A3) | (12,000 × 40–50% × 1/4 × 12 min ÷ 60 × $50) × 12 − [cost: NO DATA]<br>**$144,000–180,000 a year** before cost | **Pilot only**, after 1 has proved its accuracy |
| 6. Track the waiting time and warn | Adam Novak, all steps | **2**<br>Makes delays visible (A7), but frees no time | **2**<br>One system: a standard support platform keeps timestamps (ASSUMPTION) | No time saved, so no ROI | **Condition.** Do it before 1, to have a baseline |
| 8. Let AI decide refunds and close accounts (removed) | Billing, steps 5 and 7 | **2**<br>How many requests this covers: NO DATA. They are not among the common repeats Sofia Marin named (A10) | **5**<br>AI would change money and accounts | Not calculated | **Removed.** These decisions stay with a person (A4) |

**Do not add these savings together.** Opportunities 1 and 3 work on the same repeated questions, so a request answered automatically needs no draft.

### Does this reach management's goal?

The goal is to handle the growth with the same team (A2). If requests grow by a third again (ASSUMPTION, based on A1), the team needs (3,200–3,360) × 1/3 = **1,067–1,120 more hours a month**.

| What is running | Agent hours freed a month | Share of the extra hours |
|---|---|---|
| 1 and 2 | 420–500 | 38–47% |
| 1, 2 and 3, without counting a request twice | 570–688 | 51–64% |

**AI alone does not cover another year of the same growth.** It covers about half of it, or a little more. With 1, 2 and 3 running, the agents would be 81–89% busy after that growth, and not 97–102%: (4,267–4,480 hours − 570–688) ÷ (25 × 176 hours). So the same team can handle it, but with little room to spare. Opportunity 5 is not counted here, because it frees specialists and not agents. Opportunity 4 could close part of the gap, but its size is unknown.

### What would change the scores

- **If the other requests take less than 20 minutes,** the team is less busy and AI covers more of the growth. At 12 minutes for every request, agents would be only 55% busy, which does not fit a team that struggles with growth.
- **If a draft saves 2 minutes and not 4,** opportunity 1 frees 160–200 hours, and its value falls from 5 to 3 or 4.
- **If fewer than 40% of requests repeat,** opportunities 1 and 3 both shrink. The figure comes from one agent (A10).
- **If the cost is higher than the saving,** the opportunity does not pay back. We need a quote before a final decision.

## Still missing

| What is missing | Who can supply it |
|---|---|
| How long agents wait for the team chat and for customers | Sofia Marin, by noting it for two weeks |
| How many requests arrive without the needed details | Sofia Marin. Viktor Hale's "about a third" (A12) covers only the cases that reach specialists |
| Who maintains the wiki | Adam Novak |
| Whether the agent who sorts a request also answers it | Adam Novak |
| The real average time for each step, and the share of complicated requests | Adam Novak, by timing 100 requests |
| How long a specialist works on a case | Viktor Hale |
| How many hours a month an agent can really spend on requests, after meetings and holidays | Laura Bennett |
| The build and running cost of each opportunity | A quote from the support platform's vendor |
| The real share of repeated questions, and how many of them are simple | Adam Novak, by counting 200 closed requests |
| How many minutes a draft really saves | Sofia Marin, in a pilot |
