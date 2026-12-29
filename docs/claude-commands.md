# Claude Code command dictionary

Start Claude Code in the project root:

```bash
claude
```

Type `/` and choose a command, or type the command with its arguments. These commands also live in `.claude/commands/`.

Claude Code should ask questions and explore ideas before any spec or implementation.

## Typical flow

1. `/explore add a contact form`
2. Answer the questions.
3. `/spec-new contact-form Add a contact form`
4. Review `docs/specs/contact-form.md`.
5. `/spec-review contact-form`
6. Approve the spec.
7. `/implement contact-form ui`
8. `/gates`

## Commands

| Command | Use when | What Claude Code does |
| --- | --- | --- |
| `/commands` | You want the dictionary | Lists these commands |
| `/explore <idea>` | You have an idea, not a spec | Inspects the app, offers options, asks questions. Writes nothing. |
| `/spec-new <slug> <summary>` | You want a new capability | Asks remaining questions, then writes a `new` spec |
| `/spec-improve <slug> <summary>` | You want to change an existing feature | Asks remaining questions, then writes an `improve` spec |
| `/spec-refactor <slug> <summary>` | You want cleaner structure | Asks remaining questions, then writes a `refactor` spec that keeps behavior unless you asked to change it |
| `/spec-complete <slug>` | A draft spec already exists | Fills gaps after remaining questions |
| `/spec-review <slug>` | You want a spec checked | Finds gaps. Does not implement. |
| `/implement <slug> [role]` | The spec is approved | Builds from the spec in a worktree |
| `/gates [a11y\|security\|all]` | Work is ready to check | Runs gates and summarizes reports |
| `/status` | You want overlay, git, and Claude login state | Shows profile, local hide, `git add .` dry run, Claude plan, and login method |

## Rules for every hub session

- Ask clarifying questions before writing a spec.
- Explore alternatives before locking a design.
- Do not write `docs/specs/<slug>.md` while blocking questions remain.
- Do not implement from an idea alone.
- Implement only from an approved spec.
- If `installMode` is `local`, keep specs and harness files untracked.

## Shell helpers

The slash commands call these when needed:

```bash
./scripts/harness.sh spec new <slug> "summary"
./scripts/harness.sh spec improve <slug> "summary"
./scripts/harness.sh spec refactor <slug> "summary"
./scripts/harness.sh worktree add <role>
./scripts/harness.sh gates
./scripts/harness.sh status
```
