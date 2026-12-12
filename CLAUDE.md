# CLAUDE.md: AI Training for Non-Technical Professionals

## TLDR
This repo holds simple, practical training that teaches AI (mainly Claude) to people with little or no technical background. The goal is to cut repetitive manual work (emails, reports, spreadsheets, meeting notes) while people stay in charge of quality.

## Structure
- `presentation/index.html`: the slide deck. Slides are images plus a short title, not prose.
- `presentation/NN-topic/`: the SVG images for one lesson. `presentation/README.md` lists the lessons.
- `audiences/<audience>/`: briefs and examples for a specific audience. `audiences/teachers/BRIEF.md` is the Vietnamese teacher track.
- General lessons stay audience-neutral. Put audience-specific examples in `audiences/`.

## Audience and tone
- Non-technical professionals. English by default; an audience brief can set another language.
- Short, plain sentences. Friendly and encouraging. No jargon without an everyday analogy.
- Never make people feel behind or that their current methods are wrong.

## Core analogies (use consistently)
- **Brainpower:** one word for effort, tokens and usage. More text or more thinking uses more brainpower.
- **Tokens:** the amount of brainpower work. A short question costs less than a 20-page report.
- **Models as school levels:** Haiku = primary school, Sonnet = high school, Opus = college graduate, Fable = PhD. Pick the smallest level that does the job.
- **Effort setting:** how much brainpower Claude spends on one answer. More thinking is slower and uses the budget faster.
- **Plans:** a brainpower budget that refills every few hours and every week. Paid plans give a bigger budget and more features.
- **LLM = Chinese room:** a person following a huge rulebook replies fluently without understanding. Fluent is not the same as correct, so people check the work. A simple picture of prediction, not a scientific claim.
- **Memory:** a chat is a fresh whiteboard; memory is a handover note for a stand-in colleague.

## Slide format
- One idea per slide: a short title plus one clear illustration (PNG in the lesson folder).
- Every image and the deck follow the draw-like-me style: hand-drawn ink on white (rough.js), Architects Daughter handwriting, lowercase, one violet highlighter swipe (#7c3aed at 0.28) on the key point, at most one blue (#2f6fdb) accent, stick people only.
- Drawings are code in `presentation/make_drawings.py`. Edit the drawing there and re-render; do not hand-edit PNGs.
- Minimal text on slides. No long prompts or prose.
- Illustrations use the core analogies above and made-up data.
- Order: concepts first (AI, LLMs, tokens, different LLMs), then plans (participants subscribe to Claude Pro), then ways to use Claude (web, desktop, mobile, Claude Code, Claude in Chrome), then Claude features.

## Responsible AI rules
- Use made-up people, companies and numbers in all demos. Never real customer, employee or student data.
- AI can make mistakes: always tell people to check facts, numbers and content.
- AI drafts, the person decides.

## Keep current
Verify against Anthropic's current pages (claude.com/pricing, the models overview) before using model names, plan names, limits or reset periods. Do not hard-code prices or version numbers, except the Claude Pro monthly price in lesson 05 (participants subscribe there). Re-check it before each session.
