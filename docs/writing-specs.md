# Writing specs with the harness

Use the hub session to explore the idea, ask questions, and then write the spec. Do not start a builder until the spec is approved.

In Claude Code, start with `/explore`. The full command list is in `docs/claude-commands.md`.

## 1. Explore and ask questions

```text
/explore <idea>
```

Claude Code should inspect the current app, name whether the work is `new`, `improve`, or `refactor`, offer options, and ask blocking questions. It should not write a spec yet.

Answer those questions before the next step.

## 2. Write the spec

After the questions are answered:

```text
/spec-new contact-form Add a contact form
/spec-improve hero Improve hero keyboard access
/spec-refactor navbar Simplify navbar state without changing behavior
```

Or scaffold from the shell, then complete the file:

```bash
./scripts/harness.sh spec new contact-form "Add a contact form"
./scripts/harness.sh spec improve hero "Improve hero keyboard access"
./scripts/harness.sh spec refactor navbar "Simplify navbar state without changing behavior"
```

If you skip `/explore`, the spec command still asks questions first and waits.

## 3. Review the spec

```text
/spec-review <slug>
```

Confirm:

- kind is `new`, `improve`, or `refactor`
- target paths are real files or directories
- acceptance checks are testable
- a refactor preserves behavior unless the spec says otherwise
- no blocking open questions remain

## 4. Implement from the approved spec

```text
/implement <slug> ui
```

```bash
./scripts/harness.sh worktree add ui
./scripts/harness.sh build ui "Implement docs/specs/<slug>.md"
```

Specs stay local when `installMode` is `local`.
