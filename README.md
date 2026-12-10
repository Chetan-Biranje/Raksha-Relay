# Raksha Relay

Raksha Relay organizes two collections of n8n workflow templates originally provided by Kaamchor AI.

- `MAP2_20_agents/` contains 20 individual workflows and a bonus canvas with 12 connected workflows and a manager report.
- `MAP3_50_agents/` contains 50 workflows, including the 20 roles from MAP2 and a CEO workflow.

Import a workflow JSON into n8n and follow its setup note. Configure your own credentials and replace the `YOUR_...` placeholders before testing. The CEO workflow requires separate setup to connect its department tools.

## Tapline integrations

- [Tapline Lead Finder](tapline/lead-finder/README.md) searches Google Maps and saves leads to Google Sheets. The [MIT license](tapline/lead-finder/LICENSE) applies to the files in the Lead Finder directory.

## Tapline research and content

- [Research and content workflows](tapline/research-and-content/README.md) adds Lead Researcher, Sales Brief, Competitor Watch, Review Insights, and Video to Posts. These workflows have a no-credential sample mode and a directory-scoped MIT license.
