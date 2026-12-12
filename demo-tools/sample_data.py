"""Synthetic sample run for demo employee 1 (Maya Okafor, Tallowbrook Freight). All invented."""

TITLE = "Tallowbrook Freight: Annual Self-Assessment 2026"
EMPLOYEE = "Maya Okafor, Senior Program Manager (synthetic demo employee)"
PERIOD = "January 1, 2026 to December 31, 2026"

FIELDS = [
    ("1. Key accomplishments", [
        "In 2026 I led the Live Tracking launch across four teams (Carrier Data, Mobile App, Customer Portal and Customer Success). It went live for all 120 enterprise customers on August 14, the date we committed to in January, with no launch-day incidents. (Goal: lead the Live Tracking launch.)",
        "In February I spotted that our carrier data vendor was retiring the API that Live Tracking depends on. I added the migration to the plan and Raj Patel's team finished it in March, which kept the launch on its date and avoided an estimated six-week slip. (Goal: lead the Live Tracking launch.)",
        "I ran a monthly risk review for all six Tier 1 programs. Slipped launch dates fell from 5 of 13 in 2025 to 2 of 14 this year, beating the department's target of a 30% cut. (Goal: own the Tier 1 risk review.)",
        "I designed a weekly status template that pulls dates and risks from the tracker, and rolled it out to all nine PMs in June. It cut reporting from about three hours to 45 minutes a week per PM, roughly 560 hours back to the team this year (estimate). (Goal: find a process fix that gives PMs time back.)",
        "I also supported Finance's budget tool rollout by joining their training and answering PMO questions.",
    ]),
    ("2. Goal progress", [
        "Lead the Live Tracking launch: Met. Live for all 120 enterprise customers on August 14, the committed date.",
        "Own the monthly Tier 1 risk review: Met. All six Tier 1 programs reviewed every month; slipped launches fell from 5 of 13 to 2 of 14.",
        "Find one process fix that gives PMs time back: Met. The new status template cut weekly reporting from about 3 hours to 45 minutes for nine PMs (estimate).",
    ]),
    ("3. Recognition and feedback received", [
        "Dana Whitfield, Aug 14, launch announcement: \"Special thanks to Maya Okafor, who ran the program end to end and caught the carrier API change back in February.\"",
        "Bonusly, Dana Whitfield, Aug 16: \"For landing Live Tracking on the date we promised.\"",
        "Bonusly, Tomas Grell, Jun 18: \"The new status template saved my Fridays.\"",
        "Carmen Ito, Customer Success, Aug 15: three enterprise customers wrote in asking \"how they ever lived without Live Tracking.\"",
        "Lena Brooks invited me to present the risk review approach at the January PMO offsite so other teams can copy it.",
    ]),
    ("4. Areas for growth", [
        "Teach the risk review method beyond the PMO, starting with the January offsite session.",
        "Measure time savings directly next year, for example with a short before-and-after survey, so impact numbers rest on data rather than estimates.",
    ]),
    ("5. Overall self-rating", [
        "Rating: [for you to fill]",
        "Suggested comment: I met all three of my goals and beat the department's target for cutting slipped launches.",
    ]),
]

SOURCES = [
    ("Live Tracking launch", "Led", "Email, Dana Whitfield, 2026-08-14, \"Live Tracking is live\"; file live-tracking-launch-plan.md"),
    ("Carrier API retirement caught early", "Led", "Email, Raj Patel, 2026-02-11; email, Maya Okafor, 2026-02-12; chat, Raj Patel, 2026-03-27"),
    ("Monthly Tier 1 risk reviews", "Led", "Email, Maya Okafor to Lena Brooks, 2026-09-30, \"Q3 risk review summary\""),
    ("Weekly status template", "Led", "Email, Lena Brooks, 2026-05-20; email, Maya Okafor, 2026-06-03; impact answers from the employee"),
    ("Budget tool rollout", "Supported", "Email, Priya Nair, 2026-10-22"),
    ("Recognitions", "", "Email, Dana Whitfield, 2026-08-14; awards.csv (Bonusly, 2026-08-16 and 2026-06-18); chat, Carmen Ito, 2026-08-15; chat, Lena Brooks, 2026-11-04"),
]

CHAINS = [
    "Live Tracking launch > M1 Lead the Live Tracking launch > D1-KR1 Cut slipped launch dates 30% > O1 Real-time tracking for all enterprise customers by Q3 > C1 Reliable, visible delivery",
    "Carrier API caught early > M1 Lead the Live Tracking launch > D1-KR1 Cut slipped launch dates 30% > O1 Real-time tracking by Q3 > C1 Reliable, visible delivery",
    "Monthly risk reviews > M2 Own the Tier 1 risk review > D1-KR2 Monthly risk review for every Tier 1 program > O1 Real-time tracking by Q3 > C1 Reliable, visible delivery",
    "Status template > M3 One process fix that gives PMs time back > D2-KR1 Halve status-reporting time > C1 Reliable, visible delivery",
    "Budget tool rollout > other contributions (no goal)",
]

WORKINGS = [
    "Status template (estimate): (3 h before - 0.75 h after) x 9 PMs x 28 weeks (June to December) = 567 hours, rounded to about 560. Before and after times from the employee; Lena Brooks heard the same from three PMs.",
    "Slipped launches (measured): 5 of 13 in 2025 (38%) to 2 of 14 in 2026 (14%), a 63% cut against a 30% target.",
    "Carrier API (estimate): the Carrier Data lead estimated the pilot would have stopped for about six weeks if the June cutoff had been missed.",
]

TONE = [
    "Flagged: \"I single-handedly saved the launch.\" Raj Patel's team did the migration. Changed to: \"I spotted the API retirement early and got the migration planned, which kept the launch on its date.\" Accepted.",
]

# The chat used for the walkthrough screenshots and the video.
# (speaker, text, caption) ; speaker is "ai", "you" or "file"
CHAT = [
    ("you", "Help me write my performance review.", "Start the skill"),
    ("ai", "Happy to. First: is this your company's own assistant (like Copilot or Gemini at work) or a personal one?", "Step 1: where is it running?"),
    ("you", "Personal. It's demo data, so uploads are fine.", "Step 1: where is it running?"),
    ("ai", "Got it. Note: your company may not allow work email or files in a personal AI tool. Check your AI policy first, or use safe mode and paste your own notes instead.", "A policy warning, plus safe mode"),
    ("file", "template.docx", "Step 2: your company's own template"),
    ("ai", "I found 5 sections:\n1. Key accomplishments (300 words)\n2. Goal progress (Met / Partly / Not met)\n3. Recognition and feedback\n4. Areas for growth\n5. Overall self-rating (1 to 5)\nDid I get these right?", "It always confirms the sections first"),
    ("you", "Yes. Period is Jan 1 to Dec 31, 2026.", "Step 3: review dates"),
    ("file", "goals.docx", "Step 4: goals at every level"),
    ("ai", "Thanks. I see company goal C1, org MBO O1, department OKRs D1 and D2, and Lena's goals M1 to M3. Now share your work: email, chats, files, award exports.", "Step 4: goals at every level"),
    ("file", "emails, chats, launch plan, awards.csv", "Step 5: gather the evidence"),
    ("ai", "Here are 5 wins I found:\n1. Live Tracking launch, on time [Led] (email, Aug 14)\n2. Carrier API retirement caught early [Led] (email, Feb 11)\n3. Monthly Tier 1 risk reviews [Led] (email, Sep 30)\n4. New weekly status template [Led] (email, May 20)\n5. Finance budget tool rollout [Supported] (email, Oct 22)\nAny tags to fix or wins I missed?", "Step 6: wins, each with a source and a credit tag"),
    ("you", "Those are right.", "Step 6: wins, each with a source and a credit tag"),
    ("ai", "Win 4 has no number yet. Roughly how long did a weekly status report take before the template, and after?", "Step 7: size the impact, one question at a time"),
    ("you", "About 3 hours before, 45 minutes after. All 9 PMs use it since June.", "Step 7: size the impact, one question at a time"),
    ("ai", "So (3 - 0.75) h x 9 PMs x 28 weeks = about 560 hours back this year. I'll mark it as an estimate and show the math in the appendix.", "The math goes in the appendix"),
    ("ai", "Goal chain for win 1:\nLaunch > M1 Lead the launch > D1 Cut slipped launches 30% > O1 Tracking by Q3 > C1 Reliable delivery\nThe review names M1; the full chain goes in the appendix. OK?", "Step 8: map each win to a goal"),
    ("you", "OK. Can you say I single-handedly saved the launch?", "Step 12: tone check"),
    ("ai", "I'd tone that down: Raj's team did the migration. Try: \"I spotted the API retirement early and got the migration planned, which kept the launch on its date.\"", "Step 12: tone check catches oversell"),
    ("you", "Use yours.", "Step 12: tone check"),
    ("ai", "Done. Here's your review as paste-ready text, one block per form field, plus a Word file with the appendix: sources, goal chains, impact math and tone notes.", "Step 13: paste-ready text plus a Word file"),
    ("file", "Self-Assessment-2026.docx", "Step 13: paste-ready text plus a Word file"),
    ("ai", "If this helped, please star the project on GitHub. That's the only thanks I ask for, and this tool collects nothing.", "Step 14: a GitHub star, nothing collected"),
]
