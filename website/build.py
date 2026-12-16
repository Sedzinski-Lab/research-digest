"""Turn the pages in weeks/ into the website and the front page of this repository.

python3 website/build.py                              builds public/index.html and README.md
python3 website/build.py check weeks/2026-12-23.md    checks a new page: form, length, repeats and links
"""
import datetime, html, os, pathlib, re, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME = "Sedzinski Lab Research Digest"
WPM = 200  # a calm reading speed for people who read English as a second language
MAX_WORDS = 1090  # "About 5 minutes"
MAX_STORY, MAX_HEADLINE = 85, 14
SECTIONS = {  # heading in the page: (address, short name for the row of topics)
    "AI field news": ("ai-field", "AI news"), "Trending at AI conferences": ("conferences", "Conferences"),
    "AI tools for research": ("ai-tools", "AI tools"), "Organoids": ("organoids", "Organoids"),
    "Xenopus and live imaging": ("xenopus", "Xenopus")}
URL = r"https?://(?:[^\s()]|\([^\s()]*\))+"
LINK = re.compile(rf'\[([^\]]+)\]\(({URL})(?: +"([^"]*)")?\)')
DATE = re.compile(r"\b\d{1,2} (January|February|March|April|May|June|July|August|September|October|November|December) \d{4}\b")


def day(date):
    return f"{date.day} {date:%B %Y}"


def plain(s):
    return LINK.sub(r"\1", s).replace("*", "")


def read(path):
    """Read one page: # date, ## topic, ### headline, then the text, the lab note, the links and the source."""
    week, section, story = {"date": datetime.date.fromisoformat(path.stem), "sections": []}, None, None
    page = re.sub(r"<!--.*?-->", "", path.read_text(encoding="utf-8-sig"), flags=re.S).replace("\r", "")
    for part in re.split(r"\n\s*\n", re.sub(r"(?m)^(#+ .*)$", r"\n\1\n", page)):
        part = " ".join(part.split())
        links = [(label, url, title) for label, url, title in LINK.findall(part)]
        only_links = links and not re.sub(r"[\s·|,]", "", LINK.sub("", part))
        if part.startswith("# "):
            week["heading"] = plain(part[2:])
        elif part.startswith("## "):
            section, story = {"name": part[3:], "intro": [], "links": [], "stories": []}, None
            week["sections"].append(section)
        elif part.startswith("### ") and section:
            story = {"hook": part[4:], "summary": [], "lab": "", "links": [], "source": ""}
            section["stories"].append(story)
        elif part and not section:
            sys.exit(f"{path.name}: put this below a topic that starts with ##: {part[:60]}")
        elif only_links:
            (story or section)["links"] += links
        elif story and (lab := re.match(r"\*\*For our lab:?\*\*:? *(.+)", part)):
            story["lab"] = lab[1]
        elif story and (source := re.fullmatch(r"\*([^*].*)\*|_(.+)_", part)):
            story["source"] = source[1] or source[2]
        elif part:
            story["summary"].append(part) if story else section["intro"].append(part)
    return week


def stories(week):
    return [s for section in week["sections"] for s in section["stories"]]


def length(s):
    return len(plain(" ".join([s["hook"], *s["summary"], "For our lab " + s["lab"] if s["lab"] else ""])).split())


def words(week):
    return sum(map(length, stories(week))) + sum(len(plain(" ".join(x["intro"])).split()) for x in week["sections"])


def text(s):
    """Text with *italics*, **bold** and [links](https://...) as safe HTML."""
    out, at = "", 0
    for m in LINK.finditer(s):
        out += words_only(s[at:m.start()]) + f'<a href="{html.escape(m[2])}">{words_only(m[1])}</a>'
        at = m.end()
    return out + words_only(s[at:])


def words_only(s):
    s = re.sub(r'"([^"]*)"', "\u201c\\1\u201d", s).replace("'", "\u2019")  # curly quotes
    s = html.escape(s, quote=False)
    s = re.sub(r"\*(.+?)\*", r"<i>\1</i>", re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s))
    s = re.sub(r"(?<!<i>)\b(Xenopus|C\. elegans)\b", r"<i>\1</i>", s)  # species names in italics
    return re.sub(r"(\d) (µm|million|billion|times|January|February|March|April|May|June|July|August|September|October|November|December)\b", "\\1\u00a0\\2", s)  # keep numbers with their units


def link_row(links):
    title = next((t for _, _, t in links if t), "")
    about = f": {title}" if title else ""
    row = "".join(f'<a href="{html.escape(url)}" aria-label="{html.escape(plain(label) + about)}">{words_only(label)}</a>' for label, url, _ in links)
    return f'<p class="links">{row}</p>' if row else ""


def story_html(s):
    parts = [f'<h3>{text(s["hook"])}</h3>', *(f"<p>{text(p)}</p>" for p in s["summary"]),
             f'<p class="lab"><b>For our lab</b> {text(s["lab"])}</p>' if s["lab"] else "", link_row(s["links"]),
             f'<p class="source">{text(s["source"])}</p>' if s["source"] else ""]
    return "<article>\n" + "\n".join(filter(None, parts)) + "\n</article>"


def topic(name):
    known = {plain(k).lower(): v for k, v in SECTIONS.items()}
    return known.get(plain(name).lower()) or (re.sub(r"[^a-z0-9]+", "-", plain(name).lower()).strip("-") or "topic", plain(name))


def week_html(week):
    key, n, minutes = week["date"].isoformat(), len(stories(week)), max(1, round(words(week) / WPM))
    jump = "".join(f'<a href="#{key}-{topic(x["name"])[0]}"><span>{words_only(topic(x["name"])[1])}</span></a>' for x in week["sections"])
    body = "\n".join(f'<section id="{key}-{topic(x["name"])[0]}">\n<h2>{text(x["name"])}</h2>'
                     + "".join(f'<p class="intro">{text(p)}</p>' for p in x["intro"]) + link_row(x["links"]) + "\n"
                     + "\n".join(map(story_html, x["stories"])) + "\n</section>" for x in week["sections"])
    return f"""<div class="issue" id="{key}">
<h1 tabindex="-1">{day(week["date"])}</h1>
<p class="about">{n} short {"story" if n == 1 else "stories"} on AI news and on AI tools for our organoid and <i>Xenopus</i> work. About {minutes}\u00a0minute{"s" if minutes > 1 else ""} to read.</p>
<nav class="jump" aria-label="Topics this week">{jump}</nav>
{body}
</div>"""


def all_weeks():
    for p in (ROOT / "weeks").glob("*"):
        if not re.fullmatch(r"\d{4}-\d\d-\d\d\.md", p.name):
            sys.exit(f"weeks/{p.name}: the name must be a date, like 2026-12-16.md")
    return [read(p) for p in sorted((ROOT / "weeks").glob("*.md"), reverse=True)]


def build():
    weeks = all_weeks()
    if not weeks:
        sys.exit("There is no page in weeks/ yet.")
    repo = os.environ.get("GITHUB_REPOSITORY")
    tell = f'<a href="https://github.com/{repo}/issues/new">Tell us.</a>' if repo else "Tell us."
    page = (ROOT / "website/page.html").read_text(encoding="utf-8").replace("{{TELL_US}}", tell).replace("{{WEEKS}}", "\n".join(map(week_html, weeks)))
    (ROOT / "public").mkdir(exist_ok=True)
    (ROOT / "public/index.html").write_text(page, encoding="utf-8", newline="\n")

    newest, file = weeks[0], f'weeks/{weeks[0]["date"]}.md'
    shown = re.sub(r"(?m)^#", "##", (ROOT / file).read_text(encoding="utf-8-sig").strip())
    earlier = " · ".join(f'[{day(w["date"])}](weeks/{w["date"]}.md)' for w in weeks[1:])
    (ROOT / "README.md").write_text(f"""<!-- This page is made automatically. To correct a story, edit its page in the folder "weeks". -->

# {NAME}

{shown}

---

{f"**Earlier weeks:** {earlier}" if earlier else ""}

Written with AI and not yet checked by the lab. Found a mistake? [Correct it]({file}) or [tell us](../../issues/new). [How this works](HOW-IT-WORKS.md)
""", encoding="utf-8", newline="\n")
    print(f'Built {len(weeks)} weeks. Newest: {day(newest["date"])}, {len(stories(newest))} stories, {words(newest)} words.')


def problems(path):
    week, bad = read(path), []
    names = [plain(x["name"]) for x in week["sections"]]
    if week.get("heading") != day(week["date"]):
        bad.append(f'the first line must be "# {day(week["date"])}"')
    if names != [n for n in SECTIONS if n in names]:
        bad.append(f"the topics must be {list(SECTIONS)}, spelled like this and in this order (leave out empty ones)")
    if not stories(week):
        bad.append("there are no stories")
    if words(week) > MAX_WORDS:
        bad.append(f"{words(week)} words in total: shorten, or drop the weakest story, until it is {MAX_WORDS} or less")
    seen = {}
    for p in sorted((ROOT / "weeks").glob("*.md")):
        if p.resolve() != path.resolve():
            seen |= {s["links"][0][1]: p.name for s in stories(read(p)) if s["links"]}
    for s in stories(week):
        missing = [k for k, v in {"a summary": s["summary"], "links": s["links"], "a source line in *italics*": s["source"]}.items() if not v]
        if missing:
            bad.append(f'"{s["hook"]}": missing {", ".join(missing)}')
            continue
        if not DATE.search(s["source"]):
            bad.append(f'"{s["hook"]}": the source line needs a full date, like 8 December 2026')
        if not s["links"][0][2]:
            bad.append(f'"{s["hook"]}": the first link needs the title of the original in quotes: [Read the paper](https://... "Title")')
        if len(plain(s["hook"]).split()) > MAX_HEADLINE:
            bad.append(f'"{s["hook"]}": headline longer than {MAX_HEADLINE} words')
        if length(s) > MAX_STORY:
            bad.append(f'"{s["hook"]}": {length(s)} words, at most {MAX_STORY}')
        if s["links"][0][1] in seen:
            bad.append(f'"{s["hook"]}": its first link is already in {seen[s["links"][0][1]]}')
    return week, bad


def unreachable(week):
    """Open each link once. Some sites refuse scripts (401, 403, 429); Claude then opens the page itself."""
    bad = []
    for url in dict.fromkeys(u for x in week["sections"] + stories(week) for _, u, _ in x["links"]):
        code = subprocess.run(["curl", "-sL", "-m", "40", "-A", "Mozilla/5.0 (compatible; literature-reader)", "-o", os.devnull, "-w", "%{http_code}", url], capture_output=True, text=True).stdout
        if code in ("401", "403", "405", "429", "503"):
            print(f"open this one yourself: {url} answered {code}")
        elif code != "200":
            bad.append(f"{url} answered {code or 'nothing'}: correct the link or drop it")
        time.sleep(2)
    return bad


def check(path):
    if not path.exists():
        sys.exit(f"There is no page {path.name}. Claude wrote nothing: its notes are on the page of this run.")
    week, bad = problems(path)
    bad = bad or unreachable(week)
    if bad:
        sys.exit("\n".join(["NOT READY. Fix this first:", *bad]))
    print(f'OK: {day(week["date"])}, {len(stories(week))} stories, {words(week)} words')


if __name__ == "__main__":
    check(pathlib.Path(sys.argv[2])) if sys.argv[1:2] == ["check"] else build()
