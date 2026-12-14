# Performance & Career Advocate — V1.0.0-RC1

## [Get the Skill — open Markdown instructions](SKILL.md)

Open the skill file above in an approved AI assistant with authorized access, or copy its complete contents into a new chat. Start with: **Help me prepare my annual performance review.**


An AI skill that helps you write your annual self-review. It finds what you did this review period, sizes the impact honestly, checks it against your goals, and drafts your review only after you approve what it found.

[![Watch the 2-minute demo](docs/media/poster-play.png)](docs/media/performance-review-demo.mp4)

*Watch the 2-minute demo: made-up data, on-screen captions, no sound. Select the picture to open the video file; if it doesn't play on the page, use **View raw** or **Download** there.*

**Release status: owner-approved free 60-day public beta (RC1).** This is a release candidate, not a production-certified product.

`SKILL.md` is the exact standalone master instructions from the frozen RC1 archive. The master and universal copy-paste prompt are byte-identical. Open it in an employer-approved AI assistant with authorized repository access, or copy the complete contents into a new conversation. Ask: Help me prepare my annual performance review.

Use the root `SKILL.md` for this beta. The original implementation, build scripts, distribution packages and demo datasets are retained for reference; the older packages under `dist/` and `src/` are legacy and are not the RC1 beta. The complete RC1 distribution archive is retained separately. Platform-specific compatibility is not asserted.

The product owner has approved this free public beta. The original MIT rights remain unchanged; see the skill's license notice for the distinction between original and new material. No additional license grant is asserted.

## Getting started guide

Everything you need to use the skill, in one place. All examples use made-up companies and people.

- [At a glance](#at-a-glance)
- [Before you start](#before-you-start)
- [Set it up in your AI assistant](#set-it-up-in-your-ai-assistant)
- [How a session runs](#how-a-session-runs)
- [The two approvals](#the-two-approvals)
- [Reading your results](#reading-your-results)
- [Practice run with made-up notes](#practice-run-with-made-up-notes)
- [Check yourself](#check-yourself)
- [Tips](#tips)
- [Questions](#questions)
- [Limits and version](#limits-and-version)
- [Step-by-step screenshots](#step-by-step-screenshots)

### At a glance

**What it does:** Helps you find what you did this review period, describe it accurately, size its impact honestly, check it against your commitments and, if you want, see how ready you are for the next grade. It drafts your review only after you approve what it found.

**Who it's for:** An employee writing their own annual self-review. A manager version is not part of this release.

**What you get:** Three drafts: paste-ready text for each field of your company's form, a full review with an evidence appendix (a Word file if your assistant can make files), and a separate career assessment that only you control.

**What it won't do:** Submit anything, give you a rating, promise a promotion, invent a number or a source, or ask for a password.

### Before you start

1.  **Check your company's AI policy.** Find out whether you may use work email, files or data in the assistant you plan to use. If you're not sure, use safe mode: give it your own short summaries with confidential details taken out.
2.  **Gather what you have.** Nothing is required, and it asks for what it needs. These help most:
    - Your review period dates.
    - Your company's review form or template, with any word limits.
    - Your goals or commitments for the year, and any changes your manager approved.
    - Notes on your projects, month by month if you can. Early months are the ones people forget.
    - Praise and awards you received.
    - For a career view: the criteria for your current grade and the next one.
    - Two or three things you wrote yourself, so the draft sounds like you.
3.  **Set aside time for a conversation.** It asks focused questions, usually one at a time, and waits for your answers.

### Set it up in your AI assistant

The skill is one instruction file, [SKILL.md](SKILL.md). Any assistant that can take a long message or an attached file can try it. It hasn't been certified on any one platform yet, so check the results.

- **Paste it:** open [SKILL.md](SKILL.md), press the copy button at the top right of the file (**Copy raw file**), paste it into a new chat and send it. Then type: “Help me prepare my annual performance review.”
- **Attach the file:** if the chat says the message is too long, press **Download raw file** on [SKILL.md](SKILL.md), attach it to a new chat and type: “Follow the attached instructions. Help me prepare my annual performance review.”
- **Keep it for next time:** save it once and reuse it: a custom GPT or Project in ChatGPT, a Gem in Gemini, or a Project in Claude. If the instructions box is too small, upload the file as knowledge and write one line in the instructions: “Follow the attached instructions file.”

**At work:** a company assistant such as Microsoft 365 Copilot or Gemini for Google Workspace may be able to read your work files and email with your permission, which saves typing. Use it only if your company allows it.

### How a session runs

It's one conversation, not a form. It looks at what it can see first and asks you only what's missing.

1.  **Policy check:** It asks what your company allows, and offers safe mode if you're unsure.
2.  **Discovery:** It reads what you've allowed, covers the whole period including the early months, and lists your accomplishments with dates, sources and a credit tag. It asks short questions to jog your memory where there are gaps.
3.  **Impact:** For each big win: what it was like before, what you did, and what changed after. It asks only for missing facts, shows the math for any estimate, and leaves a win unsized rather than guess.
4.  **Goals and themes:** It links each win to the nearest real goal, keeps unplanned work, and groups related wins into a few themes.
5.  **Commitments and career:** It compares what you committed to with what happened, says plainly where something was missed and proposes a recovery. With your grade criteria, it maps your evidence to each one.
6.  **Approval 1: findings:** You review one list of everything it found. Nothing gets drafted until you approve it.
7.  **Three drafts:** Form text, the full review with its appendix, and your private career assessment.
8.  **Approval 2: final:** You approve the drafts. You submit your review yourself.

### The two approvals

Two moments need a clear yes from you. These are where you have control, so read before you approve.

**Approval 1: findings**

Check every accomplishment, credit tag, number and goal link. Fix anything wrong now. Say plainly what you approve, for example “I approve findings revision F2.” Silence or “keep going” doesn't count as approval.

**Approval 2: final drafts**

Read the drafts against the appendix. If you change a fact, it goes back to approval 1 for just that part. If you only change wording, you only re-approve the drafts.

If you stop partway, ask it for a checkpoint you can copy. It can't promise to remember your session next time.

### Reading your results

#### Where each claim comes from

| Label                  | What it means                                                     |
|------------------------|-------------------------------------------------------------------|
| Verified               | It inspected a source that supports this exact claim.             |
| Employee-reported      | You told it. It stays reported even after you approve it.         |
| Estimate               | Calculated from inputs you confirmed, with the assumptions shown. |
| Unsupported or unknown | Kept out of your review as a fact, and listed as a gap.           |

#### Your share of the credit

**Led** means you owned or drove it. **Contributed** means you did a named part. **Supported** means you helped. A team result is never shown as yours alone.

#### The short IDs

You'll see codes such as E3 or A2. They link each sentence in your review to its evidence in the appendix: E evidence, A accomplishment, B benefit, G goal, C grade criterion, R recognition, P performance gap, D development action, T theme. Pick any sentence and follow its IDs to check it.

#### Kinds of benefit

It keeps cash savings, cost avoidance, capacity released (hours freed, which is not cash), revenue enablement and non-financial value apart, and never counts a shared benefit twice.

#### Commitments and readiness

Each commitment reads **achieved**, **partly met**, **missed**, **changed** or **not assessable**. An approved change is not a miss. Grade criteria read **demonstrated**, **partial**, **gap**, **conflicting** or **unavailable**. Without your company's criteria, it says readiness can't be assessed and gives general guidance instead.

#### The three drafts

1.  **Form text:** one block per field, in your form's order, within its limits. Rating fields are left for you.
2.  **Full review and appendix:** the same text, plus a table that maps every claim to its source, credit, goal, math and any gaps.
3.  **Career assessment:** separate and private. Nothing from it goes into your review unless you say so.

### Practice run with made-up notes

Try it once with invented notes before you use your own. Set it up as above, say you'll use safe mode, then paste this when it asks about your work:

```text
Safe mode. These are my own notes (made up for practice).
Role: IT program manager at Northwind Outfitters. Review period: Jan 1 to Dec 31, 2026.
Feb: Ran the vendor review for the new help desk tool. I wrote the comparison and the team picked the tool.
Apr: Led the rollout of the help desk tool to 3 regional teams. Ticket triage used to take about 10 minutes; now about 4. Roughly 200 tickets a week.
Jun: Helped the data team clean up the asset inventory. They led it; I set up the weekly check-ins.
Aug: My goal was to retire the old ticket system by September. My manager moved the date to January because of a finance freeze.
Oct: Coached two new project coordinators. One now runs the Monday status meeting.
Nov: The CIO thanked me in the all-hands for the help desk rollout.
Goals: improve service desk efficiency; retire the old ticket system; grow the team's skills.
```

#### What good looks like

- It asks about your company's AI policy before anything else.
- It tags the rollout Led and the inventory clean-up Supported.
- For the triage time it confirms the inputs first, then shows the math (about 6 minutes saved x 200 tickets a week), and calls the result hours freed, not money saved.
- It treats the September goal as changed with approval, not missed.
- It asks whether there was anything in January or March.
- With no grade criteria, it says readiness can't be assessed.
- It writes nothing until you approve the findings.

### Check yourself

<details><summary>You say "looks fine, carry on" after the findings. Does it start drafting?</summary>

No. It needs a clear approval of that findings revision. "Carry on" is too vague to count.

</details>

<details><summary>Your project freed about 1,000 hours a year. Can the review say you saved \$50,000?</summary>

Only if spending actually went down. Otherwise it's capacity released, shown in hours.

</details>

<details><summary>You told it a number you remember. Is it now verified?</summary>

No. It stays employee-reported, even after you approve it.

</details>

### Tips

- Give it your review dates early, so it doesn't mix last year's work into this year.
- Correct credit tags as soon as you see them. A wrong tag spreads into every draft.
- Share a few writing samples. Without them it writes plainly and says the style is a guess.
- Say so when a win had no number. A clear description of what changed is still valid.
- Keep the career assessment for your own planning or a conversation with your manager. Add it to your review only on purpose.

### Questions

**Does it submit my review?**  
No. You copy the drafts and submit them yourself.

**Does it collect my data?**  
The skill has no server, sign-up or tracking. Your AI assistant's own data rules and your company's policy still apply.

**Will it give me a rating?**  
No. Rating fields are left for you to fill in.

**Can it get me promoted?**  
It can suggest asking for a promotion discussion only when your company's criteria and sustained evidence support it. The decision stays with your employer.

**What if my company has no template?**  
It uses a clearly labeled standard layout: accomplishments and impact, goal outcomes, recognition, growth and an optional promotion section.

**Do I need Business Impact Discovery too?**  
No. The two skills work on their own.

### Limits and version

- This guide covers version 1.0.0, release candidate 1, with the approved feedback note (APR-024), saved on GitHub on December 13, 2026. It is an owner-approved public beta candidate; full regression and cross-platform validation have not been completed.
- It hasn't been tested on every assistant. Long instructions can be cut off on some free plans, so attach the file if that happens.
- It can only find what it's allowed to see. It tells you which sources it searched and which it couldn't.
- After your final approval it shows one optional note asking for a GitHub star or feedback. Feedback is voluntary. GitHub Discussions must be enabled for the feedback link to work.

## Step-by-step screenshots

The same steps as the video, one picture each. Made-up data.

<details>
<summary>Show all 9 screenshots</summary>

**1. It checks your AI policy first**

<img src="docs/media/step-01.png" alt="It checks your AI policy first" width="720">

**2. Wins with dates and credit tags**

<img src="docs/media/step-02.png" alt="Wins with dates and credit tags" width="720">

**3. It asks about the early months**

<img src="docs/media/step-03.png" alt="It asks about the early months" width="720">

**4. It shows the math and calls it hours freed**

<img src="docs/media/step-04.png" alt="It shows the math and calls it hours freed" width="720">

**5. Commitments: changed is not missed**

<img src="docs/media/step-05.png" alt="Commitments: changed is not missed" width="720">

**6. No criteria, no readiness claim**

<img src="docs/media/step-06.png" alt="No criteria, no readiness claim" width="720">

**7. Findings gate: nothing drafted before your yes**

<img src="docs/media/step-07.png" alt="Findings gate: nothing drafted before your yes" width="720">

**8. Three outputs, in honest words**

<img src="docs/media/step-08.png" alt="Three outputs, in honest words" width="720">

**9. A thank-you and an optional feedback link**

<img src="docs/media/step-09.png" alt="A thank-you and an optional feedback link" width="720">

</details>
