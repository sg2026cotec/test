# Review checklist

Default items. Edit this list to match your own rules.

## Correctness
- [ ] The change does what its description says.
- [ ] Empty, missing and extreme inputs are handled.
- [ ] Errors are handled or reported, not silently ignored.

## Security
- [ ] No secret, key or password is in the code.
- [ ] External input is validated.
- [ ] Access rights are checked on the server.

## Tests
- [ ] New behaviour has a test that fails without the change.
- [ ] Existing tests pass, and none was disabled.

## Maintenance
- [ ] Names say what things are.
- [ ] No dead code, debug output or unrelated change.
- [ ] Documentation matches the new behaviour.
