# Contributing to Raksha Relay

You can contribute workflow fixes, new n8n integrations, sample inputs, documentation, or bug reports. If a change affects credentials, external writes, licensing, or multiple workflows, open an issue first so maintainers can review the approach.

## Open a pull request

1. If you have write access, make a branch from `main` in this repository. Otherwise, fork the repository and make a branch in your fork.
2. Make one focused change. For a new workflow, include the importable JSON and setup instructions. Follow the [Lead Finder example](tapline/lead-finder/README.md).
3. From the repository root, run `python3 scripts/validate_workflows.py`.
4. Import the workflow in a test n8n instance and exercise the changed path. Use sample data first, then test any required write against a disposable destination. Report the n8n version, the result, and which external services you actually tested.
5. Open a pull request targeting `Chetan-Biranje/Raksha-Relay:main`. Fill in the test results and link any related issue.

Repository owners can also do this entirely on GitHub. Open the file, select **Edit**, then choose **Create a new branch for this commit and start a pull request**. Review the diff before opening the pull request.

## Workflow checklist

- Export JSON with the workflow inactive. Describe its trigger, inputs, outputs, node credentials, and any service costs.
- Keep keys, tokens, real spreadsheet IDs, personal data, and production payloads out of exports, screenshots, and issues. Use placeholders and synthetic sample data.
- Include a manual or sample path where practical. Explain which steps send messages, change data, or consume API credits.
- Preserve upstream authorship and applicable license notices. The MIT licenses for the original Tapline integrations apply within their respective directories. For material from another project, include its provenance and confirm the license or permission that covers your proposed change.
- Report security issues privately using the instructions in [SECURITY.md](SECURITY.md).
