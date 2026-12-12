# 01. What AI Is (and Isn't)

## The problem
AI answers sound confident and polished. It is easy to trust them too much, or to dismiss them completely.

## The idea: the Chinese room
Picture a person in a room with a huge rulebook. Notes in Chinese come in under the door. The person doesn't speak Chinese, but the rulebook says which characters to send back. People outside get fluent replies and think someone understands them.

A large language model (LLM) works in a similar way. It has learned from a huge amount of text and predicts the most likely next words. This is a simple picture, not a scientific claim, but it explains the key point:

**Fluent is not the same as correct.**

## What this means in practice
| AI is good at | AI is weak at |
|---------------|---------------|
| First drafts of emails, reports, summaries | Exact facts it was never given |
| Rewriting text in a different tone | Recent events (unless it can search) |
| Turning messy notes into structure | Maths without checking |
| Brainstorming options | Knowing your company's context unless you tell it |

## Example
Ask: "Summarise the main points of our Q3 sales meeting." Without the notes, Claude may invent a plausible summary. Paste the notes, and the summary is grounded in real content.

## Copyable prompt
```
Here are my meeting notes. Summarise them in 5 bullet points.
Only use what is in the notes. If something is unclear, say so instead of guessing.

[paste notes]
```

## Expected result
Five short bullets, each traceable to the notes, plus any "unclear" flags.

## Practice
Ask Claude a factual question about your own industry that you already know the answer to. Check where it is right, and where it is fluent but wrong.
