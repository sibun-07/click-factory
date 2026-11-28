# Group pre/post subcommand hook

## Requirement
Enforce a group-level check or pass shared context state when nested subcommands execute.

## Constraints
- Implement the new feature cleanly without breaking existing Click behavior.
- Do not rely on external network access or credentials.
