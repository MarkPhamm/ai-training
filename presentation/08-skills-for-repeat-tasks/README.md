# 08. Skills for Repeat Tasks

## The problem
Some tasks follow the same steps every time: a weekly report, a standard proposal, a meeting-notes format. Writing the full prompt each time is slow, and results vary.

## The solution
A **Skill** is a saved set of instructions (and optional files) that Claude uses when the task comes up. Think of it as a recipe card: write it once, and Claude follows it every time.

## When to use what
| You want | Use |
|----------|-----|
| A one-off answer | A normal chat |
| Shared context for a topic | A Project (lesson 07) |
| The same steps and format every time | A Skill |

## Steps
1. Do the task once in a chat until the result is exactly right.
2. Ask Claude to turn it into a Skill (prompt below).
3. Save it in **Settings > Capabilities > Skills** (menu names can change; check your app).
4. Next time, just ask for the task. Claude picks up the Skill.

## Copyable prompt
```
We just produced a meeting-notes summary I am happy with.
Turn this into a reusable Skill: the steps you followed, the exact output format,
and the rules (only use what is in the notes, list action items with owners and dates).
```

## Expected result
A Skill file with a clear name, steps, output format and rules, ready to save.

## Practice
Pick one weekly task. Do it once with Claude, then turn it into a Skill and test it on new input.
