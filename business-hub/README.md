# Raksha Relay Business Hub

Import [raksha-relay.json](raksha-relay.json) once into n8n. This first release includes the Sales route with a manual trigger. The CEO Router validates and dispatches the Sales request. It does not require an AI classifier.

**Sales path:** Tapline Maps search → one selected business → Tapline Brave research → Claude Sales Brief and outreach draft → optional Google Sheets upsert. The draft is available for review in n8n.

## Run the sample

1. Download the JSON and use **Import from File** in n8n.
2. Open **Configure request**. Leave `department` as `sales` and `sample_mode` enabled.
3. Select **Execute Workflow**, then open **Sample Sales Brief**. The synthetic example makes no external requests or writes.

## Run Sales with live data

1. In **Configure request**, enter a business search, two-letter region, offer, output language, and the rank of the lead to research. Rank 1 takes the first result after deduplication. A run requests one Maps page of up to 20 results and researches one lead.
2. Bind an n8n **Header Auth** credential named for Tapline to **Find businesses via Tapline** and **Research selected lead via Tapline**. The header name is `X-API-Key`. Bind a separate Claude Header Auth credential using `x-api-key` to **Draft Sales Brief with Claude**.
3. Turn off sample mode and execute manually. Review **Sales Brief for review**. If the selected rank was unavailable, check **No matching lead**. Maps and Brave consume up to 7 Tapline credits per successful search-and-research run at the documented rates. Claude usage is billed separately.
4. To save the selected lead and its draft, set `save_to_sheet` to true and enter your spreadsheet ID. Set Google Sheets OAuth2 credentials on **Save selected lead to Sheets**. In a tab named `Leads`, use the following header row. Repeat runs for the same Place ID update the existing row.

   ```text
   Place ID	Business	Address	Website	Business phone	Rating	Review count	Maps URL	Search query	Last seen (UTC)	Research brief	Research sources
   ```

## Contributing

The [Lead Finder](../tapline/lead-finder/README.md), [Lead Researcher and Sales Brief](../tapline/research-and-content/README.md), and the Hub can be reviewed independently. Explain any change that should also carry over to the Hub in your pull request. To add another department, extend the CEO Router and add a dedicated route, sample input, and expected output on this canvas. WhatsApp, scheduled triggers, and the six other departments are outside this release.

This directory is available under the [MIT License](LICENSE).
