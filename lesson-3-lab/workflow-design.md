# Workflow design: customer support

Sources: the scores in `assessment.md` and the interviews in `process-notes.md`. The interviews are simulated. Marks: **TESTIMONY** was said by someone and not measured, **ASSUMPTION** is our own decision, **NO DATA** means no source gives it. **A1** to **A13** are the numbered answers in `process-notes.md`.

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

## Still missing

| What is missing | Who can supply it |
|---|---|
| How many minutes a draft really saves | Sofia Marin, in a pilot |
| How many requests arrive without the needed details | Sofia Marin, by counting for two weeks |
| Who will own the wiki | Adam Novak |
| The build and running cost of each opportunity | A quote from the support platform's vendor |
| Who decides refunds, legal and security questions today | Laura Bennett |
| Whether the support platform already offers AI drafts | The support platform's vendor |
| Whether the company has customers in the European Union | Laura Bennett |
| How many replies are wrong today | Adam Novak, by checking 50 replies a week for two weeks |
