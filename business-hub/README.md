# Raksha Relay Business Hub

Import [raksha-relay.json](raksha-relay.json) once in n8n. Choose a department in **Configure request**.

| Department | What this hub does |
| --- | --- |
| Sales | Finds businesses through Tapline Maps, researches one chosen lead through Tapline Brave, and drafts outreach with Claude. Optional manual runs save the lead and draft to Sheets. |
| Support | Summarizes a supplied issue and drafts a reply for review. |
| Marketing | Drafts a headline, caption, and call to action from supplied offer notes. |
| Finance | Summarizes supplied invoices and payment figures for review. |
| HR | Drafts onboarding checklists and staff coordination notes. |
| Operations | Prioritizes actions from supplied stock, delivery, or task notes. |
| Research | Summarizes supplied evidence and cites the links provided. |

Sales uses live Tapline integrations. The six other department routes take `department_notes` as input and return drafts, with no direct access to departmental systems. Both optional trigger nodes are disabled by default. The existing individual workflow collections are available from the [repository README](../README.md).

## Run the sample

1. Download the JSON and use **Import from File** in n8n.
2. Open **Configure request**. Leave `department` as `sales` and `sample_mode` enabled.
3. Select **Execute Workflow**, then open **Sample Sales Brief**. For another department, change `department` and open **Sample department output**. The synthetic example makes no external requests or writes.

## Run Sales with live data

1. In **Configure request**, enter a business search, two-letter region, offer, output language, and the rank of the lead to research. Rank 1 takes the first result after deduplication. A run requests one Maps page of up to 20 results and researches one lead.
2. Bind an n8n **Header Auth** credential named for Tapline to **Find businesses via Tapline** and **Research selected lead via Tapline**. The header name is `X-API-Key`. Bind a separate Claude Header Auth credential using `x-api-key` to **Draft Sales Brief with Claude**.
3. Turn off sample mode and execute manually. Review **Sales Brief for review**. If the selected rank was unavailable, check **No matching lead**. Maps and Brave consume up to 7 Tapline credits per successful search-and-research run at the documented rates. Claude usage is billed separately.
4. To save the selected lead and its draft, set `save_to_sheet` to true and enter your spreadsheet ID. Set Google Sheets OAuth2 credentials on **Save selected lead to Sheets**. In a tab named `Leads`, use the following header row. Repeat runs for the same Place ID update the existing row.

   ```text
   Place ID	Business	Address	Website	Business phone	Rating	Review count	Maps URL	Search query	Last seen (UTC)	Research brief	Research sources
   ```



## Run another department

Set `department` to `support`, `marketing`, `finance`, `hr`, `operations`, or `research`. Fill in `department_notes`, bind a Claude Header Auth credential to **Draft department response with Claude**, and turn off sample mode. Review **Department draft for review**. Use redacted inputs suited for your Claude account.

## Enable owner WhatsApp commands

1. Connect the WhatsApp Trigger OAuth credential to **WhatsApp owner command** and the WhatsApp Business Cloud sending credential to **Send owner WhatsApp reply**. Use a dedicated Meta app if another active workflow already uses its webhook.
2. In **Configure request**, set `owner_phone` to the allowed sender's international number with digits only and `whatsapp_phone_number_id` to the Meta Phone Number ID for the same incoming number.
3. Enable the **WhatsApp owner command** node, turn off sample mode, set `enable_whatsapp` to true, and publish on an n8n instance with a reachable webhook. Bind the Tapline and Claude credentials for the departments you intend to use. Start with a message from your own allowed number such as `sales: solar installers in Kolhapur` or `support: the customer says the technician missed the appointment`.
4. Confirm that the reply arrives only for the configured owner and matching Meta Phone Number ID. The hub replies to the owner within the inbound conversation. Customer outreach only appears as a draft.

See [WhatsApp Trigger setup](https://docs.n8n.io/integrations/builtin/trigger-nodes/n8n-nodes-base.whatsapptrigger/).

## Enable the Friday Leads report

Enable the **Friday lead activity** node, set `spreadsheet_id`, attach Google Sheets OAuth2 to **Read Leads for weekly report**, turn off sample mode, and set `enable_weekly_report` to true. Publishing enables the Friday 6 PM schedule in `Asia/Kolkata`. Review **Weekly Leads report** in the n8n execution output. It counts distinct place IDs seen during the prior seven days and how many currently have research briefs. The report reads Sheets and makes no outbound message or AI call.

## Approval Inbox

Set `save_drafts` to true and set `spreadsheet_id` in **Configure request**. In that spreadsheet, create a tab named `Raksha DraftReview`. Add these tab-separated headers to row 1, then bind Google Sheets OAuth2 on **Append to Approval Inbox**.

```text
Draft ID	Department	Title	Draft	Status	Created UTC	Lead ID
```

Live Sales, Support and Marketing drafts append as `Pending`. Edit the **Draft** cell if needed, then set **Status** to `Approved` or `Rejected`. You can configure a dropdown for the three statuses in Google Sheets. The status records your review. Customer delivery remains manual, even after approval. Sample mode creates no review rows. Re-running a request creates a new review item.

## Contributing

For a focused change, edit your department route or a [standalone template](../README.md) and include a sample input and expected output. See the [contribution guide](../CONTRIBUTING.md). This directory is available under the [MIT License](LICENSE).
