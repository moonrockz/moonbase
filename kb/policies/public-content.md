---
type: Policy
title: Public content in Moonbase
description: Check what is safe to publish before pushing a branch.
---

# Public content in Moonbase

Everything pushed to Moonbase is public, including branches and commit history.
Review the staged diff before the first push.

- Use fictional names and example paths in walkthroughs. Remove local project
  identifiers, account details and private URLs from command output.
- Keep credentials, personal profiles, access grants, configuration databases
  and run histories outside the repository.
- Check that any copied text or asset can be redistributed. Include its source
  and required attribution.

If an example depends on private information, write a smaller example that
someone outside the organization can reproduce. See the
[shared resource guide](../standards/shared-resources.md).
