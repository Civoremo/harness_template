# Specs

Explore the idea and ask clarifying questions before writing a spec. In Claude Code, start with `/explore`. See `docs/claude-commands.md`.

Write one research brief and one feature spec per change before builders start.

After questions are answered, scaffold a spec with:

```bash
./scripts/harness.sh spec new <slug> "summary"
./scripts/harness.sh spec improve <slug> "summary"
./scripts/harness.sh spec refactor <slug> "summary"
```

Then have the hub complete the spec. See `docs/writing-specs.md`.

- Research: `<feature>-research.md`
- Feature: `<feature>.md`

Builders receive the feature spec path, the active profile, and their target directory.
