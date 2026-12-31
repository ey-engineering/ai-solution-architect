# AI opportunity assessment: customer support

This document combines all six stages. The company is fictional and the interviews are simulated.

Marks: **TESTIMONY** was said by someone and not measured, **ASSUMPTION** is our own decision, **NO DATA** means no source gives it. Nothing is marked DATA, because nothing was measured. **A1** to **A13** are the numbered interview answers in `process-notes.md`.

## Executive summary

**The problem.** The support team gets a third more requests than a year ago, with the same 25 agents (A1). The agents are 73–76% busy with requests. Another year of the same growth would bring that to 97–102%.

**What we found.** Customers wait because requests stand still, not because the work is long. A normal request needs 12 minutes of work, but the first reply takes about six hours (A5, A8). Four or five of ten questions repeat, and agents write the answer again each time (A10).

**What we recommend.** AI finds the answer in checked sources and drafts the reply. An agent checks and sends every reply. A person always decides about refunds, closing accounts, legal and security.

**What it is worth.** The main solution frees 320–400 hours a month, or $192,000–240,000 a year before cost. With it alone, agents would be 88–95% busy after the growth: (4,267–4,480 hours − 320–400) ÷ 4,400. With the suggested topic and automatic answers to simple repeats added, agents would be 81–89% busy after the growth. The build cost is unknown, so the saving is also the most the solution may cost in a year.

**What must happen first.** Agree on what is urgent, check the articles, and measure the waiting time. Without this, AI would make a broken process faster.

**What we ask for.** Four weeks of preparation, then a six-week pilot with five agents and clear conditions for continuing.

## Stage 1. Observe: what we know

The brief describes a process that is "time-consuming, repetitive, and inconsistent". It gives no figures. We interviewed four people: Laura Bennett (head of support, process owner), Adam Novak (support team lead), Sofia Marin (support agent) and Viktor Hale (billing and technical specialist).

### What we decided (ASSUMPTION, Evgeny, 29 December 2026)

| Topic | Decision |
|---|---|
| What the company sells | Online subscriptions for small businesses |
| Support team | 25 agents |
| Volume | 12,000 requests a month |
| Channels | Email, chat, web form and Telegram |
| What takes the most time | Searching for information and writing replies. The time per step comes from the interviews |
| Cost of an agent hour | $50, all included |
| What management wants most | Handle the growth with the same team, without giving customers wrong answers. Decided after the interview with Laura Bennett |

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

## Stage 5. Prioritize: impact against complexity

### The placement rule

The limits are an ASSUMPTION. We already knew the scores when we wrote the rule, so the last table in this stage tests whether other limits would change the result.

| Axis | Counts as high | Counts as low | The reasoning behind the midpoint call |
|---|---|---|---|
| Impact (the business value score) | 4 or 5 | 1, 2 or 3 | A 3 frees less than 200 hours a month, about 6% of the team's work (200 ÷ 3,200–3,360). That helps, but it does not decide whether the team can handle the growth |
| Complexity | 4 or 5 | 1, 2 or 3 | A 3 needs connections or an agreed rule, but no unchecked AI answer reaches a customer. At 4, it does. That is the risk Laura Bennett fears most (A3) |

### The matrix

| | Low complexity (1–3) | High complexity (4–5) |
|---|---|---|
| **High impact (4–5)** | **Quick wins: start**<br>1. Find the answer and draft the reply (5, 3) | **Big bets: plan as a pilot**<br>3. Answer simple repeats automatically (4, 4) |
| **Low impact (1–3)** | **Fill-ins: maybe later**<br>5. Summarize the case for the specialist (3, 2)<br>2. Suggest the topic and urgency (3, 3)<br>4. Ask for missing details on arrival (3, 3)<br>6. Track the waiting time and warn (2, 2) | **Avoid: consciously**<br>8. Let AI decide refunds and close accounts (2, 5) |

The numbers in brackets are value, then complexity. Opportunity 7, an owner for the wiki, is not on the matrix because it is a condition and was not scored.

### The order

| Order | What | Why in this place |
|---|---|---|
| Before AI | 6. Track the waiting time. 7. Give the wiki an owner. Agree on what is urgent | They repair the three broken parts found in stage 3. Without a baseline, no improvement can be proven |
| First | **1. Find the answer and draft the reply** | The only quick win. An agent checks every reply |
| Next | 5. Case summary, then 2. Topic and urgency, then 4. Missing details | They add smaller gains and complete the workflow. Number 4 waits for a two-week count, because its size is unknown |
| Pilot only | 3. Answer simple repeats automatically | It depends on 1: drafts that agents send without changes show which questions are safe to automate |
| Never | 8. Refunds and closing accounts | A person decides (A4) |

**Where we depart from the matrix:** the matrix says "maybe later" for all four fill-ins. We do number 6 first, because it is how we measure everything else. We plan 5, 2 and 4 next, because the reply is only one part of the process, and requests also wait before sorting and with the specialists.

### Would another rule change the choice?

| If we change this | What happens | Does the order change? |
|---|---|---|
| Complexity 3 counts as high | Opportunity 1 becomes a big bet, so no quick win is left | No. It is still the highest value, but it must start as a pilot. We start it with a small group anyway |
| Value 3 counts as high | Opportunities 5, 2 and 4 become quick wins too | No. Opportunity 1 still frees the most hours |
| A draft saves 2 minutes and not 4 | Opportunity 1 falls to a value of 3 or 4, and may become a fill-in | Perhaps. Opportunity 5 would then free almost as many hours, 147 against 160–200. This is why the pilot must measure the minutes first |

## Stage 6. Design: the new workflow

**The idea in one sentence:** the AI prepares, a person decides and sends.

### Workflow before and after

Sofia Marin stands for whichever of the 25 agents has the request, and Viktor Hale for whichever of the six specialists has the case. "First" is the main solution, and "Next" is added after it works.

<table>
<tr><th colspan="2">Before</th><th colspan="4">After</th></tr>
<tr><th>Step</th><th>Who does it</th><th>Step</th><th>What the AI does</th><th>Approving person</th><th>When</th></tr>
<tr><td>1. Receive. An automatic message confirms the request</td><td>Support platform</td><td>1. Receive. Telegram messages sent together become one request, and the customer is asked for missing details</td><td>Nothing. This is traditional automation</td><td>Not needed: no AI output</td><td>Next</td></tr>
<tr><td>2. Sort, with no shared rule</td><td>Support agent</td><td>2. Understand the request</td><td>Suggests the topic and the urgency, using the agreed rule</td><td>Sofia Marin, support agent, confirms or changes it</td><td>Next</td></tr>
<tr><td>3. Search four places</td><td>Support agent</td><td>3. Find the answer</td><td>Searches the checked articles and old requests, and reads the customer's account. Shows its sources</td><td>Sofia Marin, support agent, opens the sources when she checks the draft</td><td>First</td></tr>
<tr><td>4. Ask the customer for details</td><td>Support agent</td><td>4. Ask the customer, only if something is still missing</td><td>Drafts the question</td><td>Sofia Marin, support agent, sends it</td><td>First</td></tr>
<tr><td>6. Write the reply from the beginning</td><td>Support agent</td><td>5. Draft and send the reply</td><td>Writes a draft with links to the sources. If there is no checked source, it writes no draft and says so</td><td>Sofia Marin, support agent, checks, corrects and sends it</td><td>First</td></tr>
<tr><td>5. Pass to a specialist, often without saying what was tried</td><td>Support agent, then specialist</td><td>6. Pass to a specialist</td><td>Summarizes what the customer needs, the account and what was tried</td><td>Sofia Marin, support agent, checks the summary. Viktor Hale, billing and technical specialist, decides the case</td><td>Next</td></tr>
<tr><td>7. Update the record and close</td><td>Support agent</td><td>7. Close and learn</td><td>Suggests a new article when a good answer had no source</td><td>Adam Novak, support team lead, approves each article (ASSUMPTION, until the wiki has an owner)</td><td>First</td></tr>
<tr><td>No step for a wrong answer</td><td>Nobody</td><td>When the AI is wrong</td><td>Nothing. The AI does not correct itself</td><td>Before sending: Sofia Marin, support agent, corrects the draft and marks why. After sending: Adam Novak, support team lead, makes sure a person writes to the customer the same day, and stops drafts on that topic until the article is fixed</td><td>First</td></tr>
<tr><td>Not defined</td><td>Nobody</td><td>When the approver is away</td><td>Nothing. A draft is never sent because time ran out</td><td>Adam Novak, support team lead, gives the request to another agent. Laura Bennett, head of support, covers for Adam Novak</td><td>First</td></tr>
</table>

### The decision logic

The rules are checked from top to bottom. Rule 1 only changes the place in the queue, so the check continues. After that, the first rule that fits is used. In the first phase an agent applies the rules. The AI only prepares the text.

| # | If | Then | Who decides |
|---|---|---|---|
| 1 | It is urgent. Proposed rule: the customer cannot pay, cannot log in or is losing data (ASSUMPTION) | It goes to the top of the queue, and the check continues with rule 2 | Support agent |
| 2 | The request is about a refund, closing an account, a legal question or security (A4) | The AI collects the facts and drafts no decision | Viktor Hale for refunds and closing accounts, Laura Bennett for legal and security (ASSUMPTION) |
| 3 | A needed detail is missing | The AI drafts one question that asks for everything at once | Support agent |
| 4 | No checked source answers it | No draft. The agent writes the reply or passes it to a specialist | Support agent, then Viktor Hale |
| 5 | Pilot only, later: it is on the approved list of simple questions | The AI replies, says that it is an AI, and offers a person | Adam Novak approves the list |
| 6 | A checked source answers it | The AI drafts a reply with links | Support agent |

### Which kind of solution fits where

| Kind | Where we use it | Why |
|---|---|---|
| Traditional automation | Receive, missing details, waiting time | The rule is fixed, so AI would add cost and risk |
| AI assists a person | Topic, search, draft, summary | The text is different every time, and a person can check it quickly |
| AI acts alone | Simple repeated questions, as a later pilot | Only where a checked article exists and nothing in the account changes |
| AI agent that takes actions | Nowhere | A wrong action on money or an account is hard to undo (A3, A4) |
| People | Refunds, closing accounts, legal, security, angry customers | These need judgment and someone who is responsible |

### Where we limit the AI on purpose

- **It cannot send a reply** in the first phase. Only an agent can.
- **It cannot change anything.** It reads the billing system but has no permission to write. If a customer's message tries to give the AI instructions, there is no action it could take.
- **It cannot answer without a source.** No checked article means no draft.
- **Its drafts can be approved too quickly.** People stop reading when most drafts are good. So Adam Novak checks 50 sent replies every week.

### Is saving 4 minutes realistic?

Our assumption frees 320–400 of 3,200–3,360 hours, which is 10–13% of the team's time. A study of 5,172 support agents found that an AI assistant raised the number of issues solved per hour by 15% on average, which equals about 13% less time per issue ([Generative AI at Work](https://arxiv.org/abs/2304.11771)). So our figure is close to a measured result, at the cautious side. The study also found small drops in quality for the most experienced agents, so we measure them separately in the pilot.

### KPIs

| KPI | Baseline | Source of the baseline | Target | Why this target |
|---|---|---|---|---|
| Requests handled per agent each month | 480 | 12,000 ÷ 25 (ASSUMPTION) | 640, when volume has grown by a third | This is management's goal: 16,000 requests with the same 25 agents (A1, A2). It needs all the phases, not only the first |
| Work time on a repeated question | 12 min | TESTIMONY (A8), one request | 8 min | Saves 4 of the 8 minutes of searching and writing |
| Time to the first reply from a person | About 6 hours | TESTIMONY (A5). The dashboard says 4 (A2) | 4 hours | Makes the number management already believes true. The AI doesn't work alone at night, so a lower target would be a promise without a reason |
| Wrong answers in the weekly check of 50 replies | NO DATA | Two weeks of checking before the start | At most 1 in 100, and none about money | A confident wrong answer about money is Laura Bennett's definition of failure (A3) |
| Drafts sent with small changes or none | 0% | No drafts exist today | 60% after three months | Her second definition of failure is that agents stop using it (A3). The 60% is an ASSUMPTION |
| Customers who come back | About 10% | TESTIMONY (A7), not counted | 8% | One in five fewer returns frees 64–67 hours a month. The target is small because nobody knows why they return |

Customer satisfaction, about 78% (TESTIMONY, A7), is a warning sign and not a target. If it falls, we stop and find out why.

### How we introduce it

All the durations are an ASSUMPTION.

| Phase | What happens | We continue only if |
|---|---|---|
| 1. Prepare, 4 weeks | Measure the baseline for two weeks. Agree on the urgency rule. Check the articles behind the 20 most common questions. Privacy and security review | The baseline exists and the articles are checked |
| 2. Pilot, 6 weeks | Main solution with 5 volunteer agents, some new and some experienced, by email and web form only. We compare them with the other 20 agents, who have the same checked articles, so the difference comes from the AI | A draft saves at least 2.5 minutes, at most 1 in 100 replies is wrong and none about money, and 60% of the drafts are used |
| 3. Whole team, 4 weeks | All 25 agents and all channels | The results stay the same as in the pilot |
| 4. Complete the workflow | Case summary, then topic and urgency, then missing details | Each one shows its own result |
| 5. Second pilot | Automatic replies to simple questions from the approved list | At least 95% of the drafts for a question were sent without changes (ASSUMPTION) |

**Why 2.5 minutes:** at 40% repeats, 4,800 requests × 2.5 min ÷ 60 = 200 hours a month. Below that, the value score falls under 4, and the solution is no longer a quick win.

**What influences the introduction:**

- **People:** agents help choose the articles and test the drafts. Laura Bennett says openly that the goal is to handle growth, not to let anyone go (A2).
- **Data and privacy:** the AI gets only the data it needs for one request. The vendor may not train its models on it. Old requests are shown only to the agent, because they contain other customers' data.
- **Integrations:** the support platform, the help center, the wiki, and the billing system as read only. We first check whether the support platform already offers this, before building anything.
- **Law:** if the company has customers in the European Union, an automatic reply must say that it comes from an AI (EU AI Act, Article 50, in force [since 2 August 2026](https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force)). A lawyer should confirm the details.

## Key assumptions, and what changes if they are wrong

| Assumption | If it is wrong | How we find out |
|---|---|---|
| 40–50% of questions repeat (TESTIMONY, A10) | At 20%, the main solution frees only 160 hours a month, and the team is still overloaded after the growth | Count 200 closed requests |
| A draft saves 4 minutes | At 2 minutes it frees 160–200 hours, worth $96,000–120,000 a year | Measure it in the pilot |
| Requests that are not repeats take 20 minutes | If they take less, the team has more free time than we think, and the problem is less urgent | Time 100 requests |
| Requests grow by a third again | With less growth, the case is about speed and quality, not about capacity | Laura Bennett's forecast |
| An agent hour costs $50 | The saving in dollars changes in the same proportion. The hours and the order do not change | Finance |

## Trade-offs we accept

| We choose | We gain | We give up |
|---|---|---|
| An agent checks every reply | No unchecked answer reaches a customer in the first phase | A draft saves about 4 minutes, not all 12 |
| Only checked articles as sources | Fewer wrong answers | Some questions get no draft |
| Four weeks of preparation before the pilot | A baseline, so we can prove the result | A later start |
| Check what the support platform offers before building | A faster and cheaper start, if it fits | Less control over how it works |

## Likely questions, with answers

| Question | Answer |
|---|---|
| Your numbers are invented. Why should we trust them? | You should trust the method, not the numbers. Each number has a mark and a visible formula. The first step of the plan is two weeks of measuring, and then we replace the assumptions |
| Why not let a chatbot answer everything? | More than half of the questions are not repeats, and a confident wrong answer about money is what Laura Bennett fears most (A3). We start with drafts, and they show us which questions are safe to automate |
| What if a draft saves only 2 minutes? | Agents would be 92–98% busy after the growth, so the goal is not reached. The pilot stops at our 2.5-minute limit, and we look at the case summary next |
| What if you never allow automatic replies? | With drafts and suggested topics only, agents would be 86–92% busy after the growth. That is possible, but tight |
| What if requests double? | Then AI is not enough. Even with all three opportunities, the work would need 114–127% of the team's time. The company would have to hire |
| What if the solution costs more than it saves? | Then we don't build it. The main solution must cost less than $192,000 a year, or it does not pay back in the weaker case |
| Why not just fix the wiki? | We do that first. In the pilot, all 25 agents have the checked articles but only 5 have the AI, so we see what the AI adds |
| What if agents approve drafts without reading them? | It will happen, so Adam Novak checks 50 sent replies every week. Links to the sources make checking faster |
| What if the AI stops working? | Agents work as they do today. The AI only adds a draft, so nothing depends on it |
| Will people lose their jobs? | No. Laura Bennett does not want to let anyone go (A2). The goal is to handle more requests with the same people |
| Why is tracking the waiting time first, if its value is only 2? | It saves no time, but without it nobody can prove that anything else worked |

## What stays open

| What is missing | What it blocks | How to get it |
|---|---|---|
| The build and running cost | The real ROI, and the final decision to build | A quote from the support platform's vendor. Ask first whether the platform already offers AI drafts |
| The real time per request, and the share of complicated ones | How busy the team really is, and every saving | Adam Novak times 100 requests |
| The real share of repeated and simple questions | The value of the main solution and of automatic replies | Adam Novak counts 200 closed requests |
| How many replies are wrong today | The baseline for the most important KPI | Adam Novak checks 50 replies a week for two weeks |
| How many minutes a draft saves | The decision to continue after the pilot | Measure it in the pilot, with Sofia Marin's help |
| How many requests arrive without details, and how long the wait is | The value of asking for missing details on arrival | Sofia Marin counts for two weeks |
| Who owns the wiki | The start of the pilot, because the AI uses only checked articles | Adam Novak names a person |
| Who decides refunds, legal and security questions today | The approval points in the workflow | Laura Bennett confirms |
| How long a specialist works on a case | The value of the case summary | Viktor Hale notes it for two weeks |
| Hours an agent can really spend on requests, after meetings and holidays | How close the team is to its limit | Laura Bennett |
| Whether the company has customers in the European Union | The wording of automatic replies | Laura Bennett, then a lawyer |

## State of the traps

| The trap | State | Detail |
|---|---|---|
| 1. Mapping the ideal process | Avoided, as far as a simulated case allows | The map shows workarounds and contradictions, such as 4 hours in the dashboard against 6 in practice |
| 2. Scoring by gut feel | Partly avoided | Every score follows a scale and has a reason. The inputs are still testimony and assumptions, so we test what happens if they are wrong |
| 3. Automating a broken process | **Found, and handled in the plan** | Three broken parts are repaired before the AI starts: the urgency rule, the wiki and the tracking of waiting time |
| 4. Forgetting the people | Avoided in the design, not yet tested | A named person approves every AI output that matters. Agents join the pilot as volunteers, and the use of drafts is a KPI |
