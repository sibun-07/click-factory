# Custom range/token ParamType validator

## Requirement
Add a custom ParamType that parses and validates a structured value and raises click.BadParameter on invalid input.

## Constraints
- Implement the new feature cleanly without breaking existing Click behavior.
- Do not rely on external network access or credentials.
