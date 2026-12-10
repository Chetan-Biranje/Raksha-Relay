# Raksha Relay research and content workflows

Import any workflow below into n8n and run it manually. Sample mode is enabled by default. It uses fictional fixtures and example drafts with zero API calls or external writes.

| Workflow | Purpose | Tapline per live run |
|---|---|---|
| [Lead Researcher](lead-researcher.json) | Company brief and sources, with optional Leads Sheet update | 5 credits for one request |
| [Sales Brief](sales-brief.json) | Rank up to 10 reviewed leads and draft outreach | 0 |
| [Competitor Watch](competitor-watch.json) | Compare observed public ad IDs between runs | 3 credits for one request |
| [Review Insights](review-insights.json) | Identify recurring themes in public reviews | 3 credits for one request |
| [Video to Posts](video-to-posts.json) | Draft five formats from YouTube captions | 2 credits for one request |

## Credentials

1. For live data workflows, create a Tapline key in the [Tapline dashboard](https://tapline.sh/dashboard). Add a **Header Auth** credential named for Tapline, set the header name to `X-API-Key`, and select it on **Fetch Tapline data**.
2. Create a separate Claude **Header Auth** credential with the header name `x-api-key`. Select it on **Draft with Claude**. Claude usage is billed separately. The model can be changed in **Configure**.
3. Set `sample_mode` to false in **Configure** after setting the workflow inputs. Check **Draft for review** after each live run. These workflows do not send emails or post to social media.

### Lead Researcher

Enter one company, city, and optional official website. To save the brief in the Lead Finder Sheet, add `Research brief` and `Research sources` headers to its `Leads` tab. Set `place_id` from an existing row, `spreadsheet_id`, and `save_to_sheet` to true. Select a Google Sheets OAuth2 credential on the Sheets node. Leave saving off to review output in n8n.

### Sales Brief

Paste 1–10 reviewed leads as a JSON array in `leads_json`. Each item takes `company`, `brief`, and `sources` (an array of URLs). Update `offer`. This workflow uses the supplied briefs and makes no Tapline requests.

### Competitor Watch

Enter an advertiser search term and country. After each run, save `context.observed_ad_ids` and paste it into `previous_ad_ids` on the next run for a comparison. This workflow examines one page of active ads and runs manually.

### Review Insights

Set `feature_id` to the value from the raw Tapline response in the Lead Finder's search node (format `0x…:0x…`). Set the region. The workflow analyzes up to 20 recent reviews. Reviewer names and profile details are omitted from the model request.

### Video to Posts

Enter a YouTube video ID or supported video URL for content you can repurpose. Set the exact language of an available subtitle track in `caption_language` and the desired draft language in `output_language`. The model receives up to 20,000 transcript characters.

For a lead workflow, run [Tapline Lead Finder](../lead-finder/README.md) first, pick companies from the Leads tab, then run Lead Researcher for each company. Copy the reviewed briefs into Sales Brief when you are ready to prioritize outreach.

The files in this directory are licensed under the [MIT License](LICENSE).
