# How this works

Every Wednesday at about 7:00, GitHub starts Claude. Claude looks for news, checks it and adds one new page to the folder [weeks](weeks). Then the [website](https://sedzinski-lab.github.io/research-digest/) updates itself. Everything runs online, and you can change everything in the browser.

**Everyone can read this repository and the website.** Never put unpublished results or private information here.

| You want to… | Do this |
|---|---|
| correct a story | Open its page in [weeks](weeks), click the pencil, change the text and click **Commit changes**. The website follows in a few minutes. |
| remove a week | Open its page in [weeks](weeks), click **…** and then **Delete file**. |
| change the topics or the style | Edit [instructions.md](instructions.md). Claude reads it before every run. |
| try it without publishing | Open **Actions**, then **Digest**, then **Run workflow**, and leave the box empty. The new week appears on the page of that run. |
| publish a new week now | The same, but tick the box. |
| change the day or the time | Edit the line that starts with `cron` in [digest.yml](.github/workflows/digest.yml). |
| change the design | Edit [page.html](website/page.html). |

If a run fails, the website stays as it was. You can see what went wrong under **Actions**.

## The key

GitHub uses a Claude plan through a key with the name `CLAUDE_CODE_OAUTH_TOKEN`. It is stored under **Settings**, then **Secrets and variables**, then **Actions**. Nobody can read it there, but anyone who can edit this repository could use it. Give write access only to people you trust.

The key works for one year. Then make a new one with the command `claude setup-token` and save it under the same name.
