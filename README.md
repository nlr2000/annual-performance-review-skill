# Performance Review Helper

> It's annual performance review season. Can you remember everything you accomplished this year?

A free skill that helps you write your self-review. It finds your wins from the year, tags your part in each (led, contributed, supported), helps you put a number on the impact, ties each win to a goal, and writes it all into **your company's own review template**, with every claim traced to a source in an appendix.

It's a set of instructions for the AI assistant you already use. There is no app, no server and no sign-up, and it collects nothing.

## What you get

- Paste-ready text, one block per field of your review form
- A Word file with the full review plus an appendix: sources, goal chains, impact math and tone notes

## Before you start: check your company's AI policy

Your company may not allow work email or files in a personal AI tool. Check your AI policy first. If you're unsure, use **safe mode**: instead of uploading email or files, you paste your own short notes about your work. Everything else works the same, and sources in the appendix read "employee summary".

If you run it in your company's own Copilot or Gemini, it reads only what you can already see.

## Install

| Assistant | How |
|---|---|
| **Claude** | Download `dist/claude/performance-review.zip`. In Claude, open Settings, then Capabilities, then Skills, and upload the zip. Then say "help me write my performance review". |
| **Microsoft Copilot** (work) | Create an agent in Copilot and paste `dist/copilot/instructions.txt` into its Instructions box. |
| **Gemini** | Create a Gem and paste `dist/gemini/instructions.txt` into its Instructions box. |
| **Any assistant, including free plans** | Copy `dist/prompt/copy-prompt.txt`, paste it as your first message in a new chat, and send. |

Menu names change; if a step doesn't match what you see, look for "skills", "agents" or "Gems" in your assistant's help.

## What it will ask you for

1. Your review template (paste it, or upload a Word, PDF or screenshot of the form). It always lists the sections back to you to confirm before writing.
2. The review period dates.
3. Your goals at any level: company, org, department, manager, MBOs, OKRs.
4. Your work: from your work data, uploads, or pasted notes in safe mode.
5. Optional: award exports (for example Workday or Bonusly) and last year's review.

## Try it with demo data

`demo-data/` has three made-up employees at made-up companies (a program manager, a software engineer and a marketing manager), each with a template, goals, emails, chat snippets, files and awards. Everything there is invented. `samples/` holds a finished sample review made from the program manager's data.

## For contributors

All versions come from one file, `src/instructions.md`. Edit only that, then run:

```
python3 build.py
```

It writes the Claude skill, the Copilot and Gemini paste-ins, the copy-and-paste prompt and the shared impact question set into `dist/`, and checks the Copilot version fits its 8,000-character limit. Blocks marked `<!-- only: claude -->` (or `copilot`, `gemini`, `prompt`) appear only in that version.

The impact questions in `dist/shared/impact-questions.md` are shared with the Business Impact Discovery skill.

## Thanks

If it helped, please star this repo. That's the only thanks asked for.

## License

MIT. See `LICENSE`.
