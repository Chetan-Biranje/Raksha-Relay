# Raksha Relay

**Start here:** Import the [Business Hub](business-hub/README.md) once to use seven department routes, including integrated Sales, optional owner WhatsApp commands, an Approval Inbox, and a Friday Leads report.

Raksha Relay organizes two collections of n8n workflow templates originally provided by Kaamchor AI.

- `MAP2_20_agents/` contains 20 individual workflows and a bonus canvas with 12 connected workflows and a manager report.
- `MAP3_50_agents/` contains 50 workflows, including the 20 roles from MAP2 and a CEO workflow.

Import a workflow JSON into n8n and follow its setup note. Configure your own credentials and replace the `YOUR_...` placeholders before testing. The CEO workflow requires separate setup to connect its department tools.

## Tapline integrations

- [Tapline Lead Finder](tapline/lead-finder/README.md) searches Google Maps and saves leads to Google Sheets. The [MIT license](tapline/lead-finder/LICENSE) applies to the files in the Lead Finder directory.

## Tapline research and content

- [Research and content workflows](tapline/research-and-content/README.md) adds Lead Researcher, Sales Brief, Competitor Watch, Review Insights, and Video to Posts. These workflows have a no-credential sample mode and a directory-scoped MIT license.

## Contributing

Contributions to workflows and documentation are welcome. Read the [contribution guide](CONTRIBUTING.md), [report a bug or request a workflow](https://github.com/Chetan-Biranje/Raksha-Relay/issues/new/choose), or review the [security reporting policy](SECURITY.md).

Run `python3 scripts/validate_workflows.py` before opening a pull request. It checks the workflow JSON and connections without running any automation.
