# Tapline Lead Finder

This manual n8n workflow searches Google Maps through Tapline and saves public business listings to Google Sheets. It needs no language model. It performs one request per run, with a limit of 20 places, and never sends outreach.

## Setup

1. Download [the workflow JSON](tapline-lead-finder.json) and import it in n8n.
2. Create a key in the [Tapline dashboard](https://tapline.sh/dashboard). In n8n, create a **Header Auth** credential with name `X-API-Key` and your key as its value. Select the credential in **Search Google Maps via Tapline**.
3. Create a Google spreadsheet with a tab named `Leads`. Paste this tab-separated header row into cell A1:

   ```text
   Place ID	Business	Address	Website	Business phone	Rating	Review count	Maps URL	Search query	Last seen (UTC)
   ```

4. In **Save leads to Google Sheets**, choose your Google Sheets OAuth2 credential, replace `YOUR_SPREADSHEET_ID` with the ID from the spreadsheet URL, and confirm the `Leads` tab and `Place ID` match column.
5. In **Configure search**, enter a query such as `solar installers in Kolhapur, Maharashtra, India`. Set the two-letter region to `in` for India. Select **Execute Workflow**.

The Sheets node appends new place IDs and updates existing ones. Optional fields can be blank. An empty result makes no changes. The workflow requests the first page only, and Tapline lists a cost of 2 credits per block of up to 20 requested results. See [Tapline Google Maps](https://tapline.sh/google-maps) and [n8n Google Sheets setup](https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.googlesheets/sheet-operations/).

The files in this directory are available under the [MIT License](LICENSE). Tapline is an external service requiring an account and credits.
