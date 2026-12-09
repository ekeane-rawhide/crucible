# Crucible: instructions for Claude

This repo is a hypothesis engine. Follow these rules in every session.

- Use `/crucible`, `/conjecture` and `/falsify` for their jobs. Read the
  skill file before applying it.
- Work for a path stays inside `paths/<name>/`. Templates are in `templates/`.
- Never describe a hypothesis as a finding, law or discovery before a
  `/falsify` verdict says "Survived", and cite the attack it withstood.
- The adversary must be a separate subagent with no stake in the outcome.
  Do not self-review in place of it.
- Append to `LEDGER.md` verbatim: predictions before runs, results after.
  Never edit earlier entries; add corrections below them.
- Report bad news first: if nothing survived, say that plainly.
- Never fabricate data, results or citations. If a test cannot run, say
  what is blocked.
