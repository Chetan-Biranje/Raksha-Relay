# Raksha Relay

**Start here:** Import the [Business Hub](business-hub/README.md) once to use seven department routes, including integrated Sales, optional owner WhatsApp commands, an Approval Inbox, and a Friday Leads report.

The repository contains the Business Hub and standalone Tapline workflows. Earlier revisions included workflow collections from Kaamchor AI.

Configure your own n8n credentials and replace the `YOUR_...` placeholders before testing live integrations.

## Tapline integrations

- [Tapline Lead Finder](tapline/lead-finder/README.md) searches Google Maps and saves leads to Google Sheets. The [MIT license](tapline/lead-finder/LICENSE) applies to the files in the Lead Finder directory.

## Tapline research and content

- [Research and content workflows](tapline/research-and-content/README.md) adds Lead Researcher, Sales Brief, Competitor Watch, Review Insights, and Video to Posts. These workflows have a no-credential sample mode and a directory-scoped MIT license.

## Contributing

Contributions to workflows and documentation are welcome. Read the [contribution guide](CONTRIBUTING.md), [report a bug or request a workflow](https://github.com/Chetan-Biranje/Raksha-Relay/issues/new/choose), or review the [security reporting policy](SECURITY.md).

Run `python3 scripts/validate_workflows.py` before opening a pull request. It checks the workflow JSON and connections without running any automation.

## AI assistance

AI tools may assist with work in this repository. Contributors should review and verify AI-assisted changes before submitting them.
