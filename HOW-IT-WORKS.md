# How this works

Every Wednesday at about 7:00, GitHub starts Claude. Claude looks for news, checks it and adds one new page to the folder [weeks](weeks). Then the website and the front page of this repository update themselves. Everything runs online, and you can change everything in the browser.

| You want to… | Do this |
|---|---|
| correct a story | Open its page in [weeks](weeks), click the pencil, change the text and click **Commit changes**. The website follows in a few minutes. |
| remove a week | Open its page in [weeks](weeks), click **…** and then **Delete file**. |
| change the topics or the style | Edit [instructions.md](instructions.md). Claude reads it before every run. |
| try it without publishing | Open **Actions**, then **Digest**, then **Run workflow**, and leave the box empty. The new week appears on the page of that run. |
| publish a new week now | The same, but tick the box. |
| change the day or the time | Edit the line that starts with `cron` in [digest.yml](.github/workflows/digest.yml). |
| change the design | Edit [page.html](website/page.html). |

If a run fails, GitHub sends an email to the person who last changed the schedule. The website then stays as it was.

## Keys

They are stored under **Settings**, then **Secrets and variables**, then **Actions**. Nobody can read them there, not even you.

| Name | What it does |
|---|---|
| `CLAUDE_CODE_OAUTH_TOKEN` | Lets GitHub use your Claude plan. Make it with the command `claude setup-token`. It works for one year, then make a new one. |
| `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID` | Put the website online for lab members. Without them, the digest can be read only here on GitHub. |

Anyone who can edit this repository could use these keys through it. Give write access only to people you trust.
