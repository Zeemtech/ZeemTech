# ZeemTech Ship

Use a chat with GitHub write access and the ZeemTech Ship skill installed. Replace OWNER/REPO and describe the change in the same message.

> $zeemtech-ship Send the code above to OWNER/REPO under src/. Run the relevant tests and open a draft pull request. Leave the default branch unchanged.

For a public repository, state that public sharing is intended. For a preview, add “dry run” to skip all writes. A draft in a public repository is public.

## Review

1. Check the destination, changed files and test results in the returned link.
2. Review the draft pull request and wait for required checks.
3. Mark it ready and merge only when you want to accept the change. Check any hosting workflows first.

## Recovery

If publication stops, provide the returned branch and commit to resume. Check for an existing pull request before retrying. To discard a draft, close it and remove its branch after review. Revert a merged change through a new pull request.

## Verify this example

Run `python3 docs/ship/verify.py` from the repository root. The check verifies the guide and confirms the profile README is unchanged from the base commit. Pass another base commit as the first argument for later use. This example does not install the skill or configure hosting.
