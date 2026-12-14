# Gas Detection Market Intelligence

A public-source weekday headline briefing focused on **new detection technology, BESS, marine alternative fuels**, and secondarily data centers, oil & gas and chemicals.

## Deploy in GitHub (no credentials required)

1. Extract this package locally. In your repository (`Xiaomi1017/gas-detection-intelligence`), select **Add file > Upload files** and upload the extracted `.github/workflows/daily-briefing.yml`, `scripts/briefing.py`, `tests/test_briefing.py`, `.gitignore`, and `README.md` while preserving folder paths. For nested paths, GitHub's web editor can create files using names such as `.github/workflows/daily-briefing.yml`; alternatively use GitHub Desktop to copy the extracted folders and commit.
2. In **Settings > General > Features**, enable **Issues** if needed.
3. In **Settings > Actions > General > Workflow permissions**, allow **Read and write permissions** if your repository policies permit it. The workflow requests only `contents: read` and `issues: write`.
4. Select **Actions > Gas Detection 08:30 Briefing > Run workflow** for the first test.
5. Read the created Issue titled `Gas Detection Briefing | YYYY-MM-DD` and download the Markdown run artifact if desired.
6. Scheduled runs occur at **00:30 UTC, Monday–Friday**, which equals **08:30 China Standard Time**. GitHub Actions schedules may be delayed and are not a guaranteed precise-time delivery mechanism.

## What it does

- Fetches public RSS search headlines, with links and publication timestamps.
- Separates headlines into six sectors.
- Creates one GitHub Issue per Shanghai date, avoiding duplicate issues on reruns.
- Uploads the Markdown report as a workflow artifact for 30 days.
- Displays fixed baseline workpoints clearly labeled as not synchronized.

## What it does NOT do

- It does **not** read Outlook, Teams, OneDrive, SharePoint or CRM.
- It does **not** provide an AI-verified summary or update your Excel workbook.
- It does **not** send Teams messages. Microsoft 365 integration requires a separate authorized Power Automate or Microsoft Graph setup.
- It does **not** guarantee that public RSS feeds return articles, and does not verify article claims.

## Security

Keep customer emails, workbooks, internal tracker data, tenant details, secrets, and tokens **out of a public GitHub repository**. The `.gitignore` excludes Excel workbooks and `.env` files, but GitHub web uploads can bypass that safeguard. Review files before committing. No secrets are required for the basic GitHub Issue briefing.

## Local tests

```bash
python -m unittest discover -s tests -v
```

## Troubleshooting

- No Issue: confirm Issues are enabled and Actions has permission to write issues.
- Feed unavailable: inspect the generated briefing's **Coverage gap** note and Actions logs.
- Workflow not visible: check that `.github/workflows/daily-briefing.yml` is on the default branch.
- Scheduled run late: GitHub schedules are best effort; use Power Automate if delivery at 08:30 exactly is essential.
