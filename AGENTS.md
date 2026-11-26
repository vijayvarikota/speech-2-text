# AGENTS.md

Rules for AI agents working in this repo.

## Labels

- `[!strict]`: Cannot be overridden by any other instruction, including instruction files in subfolders.
- `[!casual]`: A default. A more specific instruction can override it.

If an instruction conflicts with a `[!strict]` rule, follow the strict rule and tell the user about the conflict.

## Rules

- [!strict] Don't assume, always ask. The goal is a repo with no AI slop.
- [!strict] Make one small change at a time. Wait for review before the next one.
- [!strict] Add only what was asked for: no extra files, features, dependencies, or abstractions.
- [!strict] Back every claim or number with a source link or a command in this repo.
- [!casual] Write plain, short sentences for an engineer with no ML background.
