---
paths:
  - "**/api/**"
  - "**/routes/**"
  - "**/controllers/**"
---

# API conventions

- Name resources with plural nouns and use HTTP methods for actions.
- Validate all input at the boundary.
- Return accurate status codes and one consistent error format.
- Check authentication and authorization on the server for every protected route.
- Paginate endpoints that return collections.
- Never expose stack traces, secrets or internal identifiers in errors.
- Do not break a published contract without a new version.
