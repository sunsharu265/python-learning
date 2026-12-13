# 10. Customer Discovery - find out what people really need before you build

> Status: Upcoming. The last foundation topic: it decides WHAT to build with everything you learned in topics 1-9.

> **Note:** You wrote "Custom Discovery". This folder assumes **Customer Discovery**
> (finding out what real users need before building). If you meant something else,
> tell Claude and this folder will be redone.

## Why it matters (real life)

Before opening a tea stall near an office, a smart person stands outside for a week
and talks to the office workers: When do you drink tea? Where do you buy it now? What
annoys you about it? Most products fail not because the code is bad, but because
nobody needed them. Customer discovery is how you avoid building the wrong thing
well.

## Subdivisions

| # | Subtopic | Real-life example | Key syntax / commands |
|---|----------|-------------------|-----------------------|
| 1 | What it is and why products fail | A beautiful restaurant opened where nobody walks by | "build -> nobody uses it" vs "learn -> then build" |
| 2 | Problem vs solution | People do not want a drill, they want a hole in the wall | write the problem without mentioning your idea |
| 3 | Customer segments and personas | The tea stall serves office staff at 4 PM, not college students at midnight | persona card: who, situation, pain, current fix |
| 4 | Hypotheses | "I think office workers will pay Rs 15 for chai delivered to their desk" | "We believe [who] has [problem] because [reason]" |
| 5 | Interview techniques (The Mom Test style) | Your mother says your idea is great - because she loves you, not because it is | ask about their past, not your future idea |
| 6 | Avoiding leading questions | "Wouldn't it be great if...?" always gets a polite yes | open questions: "Tell me about the last time..." |
| 7 | Synthesizing notes | Sorting 50 sticky notes into piles that say the same thing | affinity mapping, patterns, quotes |
| 8 | MVP (minimum viable product) | Selling tea from a flask for a week before buying a stall | smallest test that proves or kills the hypothesis |
| 9 | Validating with data and metrics | Counting cups sold each day, not asking "did you like it?" | sign-ups, repeat use, money paid, conversion % |
| 10 | Findings to user stories and backlog | Turning customer complaints into a to-do list for the cook | "As a [user], I want [goal], so that [reason]" |

## Cheat sheet

### Interview questions: do and don't

| Don't ask (gives false hope) | Ask instead (gives facts) |
|------------------------------|---------------------------|
| "Would you use an app that...?" | "How do you handle this today?" |
| "Do you think this is a good idea?" | "Tell me about the last time this happened." |
| "Would you pay Rs 99 for it?" | "What have you already spent money or time on to fix this?" |
| "Wouldn't it be easier if...?" | "What is the hardest part about...?" |
| "Do you like this feature?" | "Why was that a problem? What happened next?" |
| Talking about your idea for 10 minutes | Listening 80% of the time |

### Templates

```text
HYPOTHESIS
We believe  [customer segment]
has the problem  [problem]
because  [reason / evidence].
We will know we are right when  [measurable signal, e.g. 6 out of 10 say they
already tried to fix it].
```

```text
PERSONA CARD
Name / role:        Ravi, owner of a small kirana shop in Chennai
Situation:          Takes orders on WhatsApp, writes them in a notebook
Pain:               Loses orders, forgets who has paid
Current fix:        Asks his son to check the notebook every night
What he would pay:  ?  (find out from what he already spends)
```

```text
INTERVIEW NOTES (one page per person)
Date / person / segment:
Their words (exact quotes):
Problems mentioned (and how painful, 1-5):
What they do today to solve it:
Money or time already spent on it:
Surprises (what I did not expect):
```

```text
USER STORY
As a  [kirana shop owner]
I want  [to see all unpaid orders in one list]
so that  [I can collect money before the month ends].
Acceptance: shows customer name, amount, date; sorted oldest first.
```

## Practice

Lessons are created one subtopic at a time when you reach this topic: type
`/teach-lesson` in Claude Code. Topics here use worksheets (`.md` files), not code.

Warm-up questions to think about now (write answers in
`learning/10_customer_discovery/my_solutions/warmup.md`):

1. Think of an app you stopped using. What problem was it trying to solve? Why did
   it not solve it for you?
2. Rewrite this as an open, non-leading question: "Wouldn't it be useful to order
   chai from your desk?"
3. For the e-commerce shop you are building, who is the customer: the buyer, the
   seller, or both? Write one problem for each.
4. Your friend says "I would definitely use that!" Why is that weak evidence? What
   would be strong evidence?

## Final projects

1. **Five real interviews (thread project)** - talk to 5 small shop owners (kirana,
   bakery, tailor) about how they take and track orders today. Use the interview
   notes template. Do not mention your e-commerce app until the last 2 minutes.
2. **Synthesis board** - put every quote from the 5 interviews on sticky notes (paper
   or Miro), group them, and name the top 3 problems with how many people said each.
3. **MVP and backlog** - pick the top problem, design the smallest test (a Google
   Form, a WhatsApp group, a one-page site), run it for one week, and write 5 user
   stories for the features of the Learning Shop (`learning/shop_project/`) that the data
   supports.
