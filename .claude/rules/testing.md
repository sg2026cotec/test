---
paths:
  - "**/*.test.*"
  - "**/*.spec.*"
  - "**/test_*.py"
  - "**/*_test.*"
  - "**/tests/**"
---

# Testing

- Test observable behavior, not implementation details.
- Add a regression test with each bug fix. Check that it fails without the fix.
- Cover error and boundary cases as well as the normal case.
- Keep tests independent of order, the clock and the network.
- Never skip or weaken a test to make the suite pass.
