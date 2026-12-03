"""Regenerate index.html and README.md for embodied-notes and rsi-notes.

Add a report: put its folder in the repo, add a tuple to REPOS below, then run
    python3 gen.py <dir that contains embodied-notes/ and rsi-notes/>
"""
import html, pathlib, sys

BASE = pathlib.Path(sys.argv[1])
SITE = "https://haochen2115.github.io"

REPOS = {
    "embodied-notes": {
        "title": "Embodied AI Notes",
        "tagline": "Notes and technical reports from my experiments on embodied agents: robots that live in homes, wear out, and take on chores.",
        "tagline_zh": "我在具身智能方向的实验笔记与技术报告：住进家里、会变老、会主动接手家务的机器人。",
        "reports": [
            ("nobody-told-it", "2026-10-30", "Nobody Had to Tell It",
             "Can a home robot go from doing what it is asked to holding a household duty?", "zh/"),
            ("settling-in", "2026-10-21", "Settling In",
             "Does a home robot get better the longer it lives in a home?", "zh/"),
            ("aging-arm", "2026-10-12", "The Aging Arm",
             "Can a language-model agent notice its robot body wearing out, and cope?", "zh/"),
        ],
    },
    "rsi-notes": {
        "title": "RSI Notes",
        "tagline": "Notes and technical reports from my experiments on self-improving agents, many of them measured through games.",
        "tagline_zh": "我在自我改进 agent 方向的实验笔记与技术报告，很多以游戏为测试场。",
        "reports": [
            ("GamePlayRSI", "2026-11-16", "GamePlayRSI",
             "Measuring the self-improvement of models with games.", "zh.html"),
            ("minimal-rsi", "2026-11-03", "Minimal-RSI",
             "Does practicing on a smaller model make a model better at improving itself?", "zh/"),
            ("nthgame-report", "2026-10-12", "How far are we from a lifelong game agent?",
             "A self-programming agent on browser games and Pokémon battles: what it learns does not transfer.", "zh.html"),
        ],
    },
}

CSS = """
:root { --bg:#f7f7f4; --paper:#fff; --ink:#17191b; --ink-2:#4a5056; --ink-3:#7b8188; --rule:#dedfda; --accent:#b5501c; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --bg:#131516; --paper:#1b1e20; --ink:#ecedee; --ink-2:#b7bcc1; --ink-3:#8b9197; --rule:#2e3337; --accent:#f08a52; color-scheme:dark; } }
:root[data-theme="dark"] { --bg:#131516; --paper:#1b1e20; --ink:#ecedee; --ink-2:#b7bcc1; --ink-3:#8b9197; --rule:#2e3337; --accent:#f08a52; color-scheme:dark; }
* { box-sizing:border-box; }
html,body { margin:0; }
body { background:var(--bg); color:var(--ink); font:400 16.5px/1.7 "IBM Plex Sans","PingFang SC","Noto Sans SC",sans-serif; }
.wrap { max-width:760px; margin:0 auto; padding:64px 16px 72px; }
.eyebrow { font:500 13px/1 "IBM Plex Mono",monospace; letter-spacing:.06em; text-transform:uppercase; color:var(--ink-3); }
.eyebrow a { color:inherit; text-decoration:none; }
.eyebrow a:hover { color:var(--accent); }
h1 { font:700 clamp(34px,6vw,48px)/1.1 "Newsreader",Georgia,serif; margin:14px 0 12px; }
.lede { color:var(--ink-2); margin:0; }
.lede + .lede { margin-top:4px; }
ol { list-style:none; padding:0; margin:40px 0 0; border-top:1px solid var(--rule); }
li { padding:22px 0; border-bottom:1px solid var(--rule); display:grid; gap:6px; }
.meta { font:400 13px/1 "IBM Plex Mono",monospace; color:var(--ink-3); }
h2 { font:600 22px/1.3 "Newsreader",Georgia,serif; margin:0; }
h2 a { color:var(--ink); text-decoration:none; }
h2 a:hover { color:var(--accent); }
p.d { margin:0; color:var(--ink-2); }
.links { font-size:14px; display:flex; gap:16px; }
.links a { color:var(--accent); text-decoration:none; }
.links a:hover { text-decoration:underline; }
footer { margin-top:40px; font-size:14px; color:var(--ink-3); }
footer a { color:var(--ink-2); }
"""


def page(name, cfg):
    e = html.escape
    items = "\n".join(
        f"""<li><span class="meta">{date}</span>
<h2><a href="{slug}/">{e(title)}</a></h2>
<p class="d">{e(desc)}</p>
<div class="links"><a href="{slug}/">Read (English)</a><a href="{slug}/{zh}">中文</a><a href="https://github.com/haochen2115/{name}/tree/main/{slug}">Source</a></div></li>"""
        for slug, date, title, desc, zh in cfg["reports"]
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(cfg["title"])}</title>
<meta name="description" content="{e(cfg['tagline'])}">
<meta name="author" content="Hao Chen">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,600;6..72,700&family=IBM+Plex+Sans:wght@400;500&family=IBM+Plex+Mono:wght@400;500&display=swap">
<style>{CSS}</style>
</head>
<body>
<main class="wrap">
<div class="eyebrow"><a href="{SITE}/">Hao Chen</a> · Reports</div>
<h1>{e(cfg['title'])}</h1>
<p class="lede">{e(cfg['tagline'])}</p>
<p class="lede">{e(cfg['tagline_zh'])}</p>
<ol>
{items}
</ol>
<footer><a href="{SITE}/">← All projects</a> · <a href="https://github.com/haochen2115/{name}">GitHub</a></footer>
</main>
</body>
</html>
"""


def readme(name, cfg):
    rows = "\n".join(
        f"| {date} | [{title}]({SITE}/{name}/{slug}/) | [中文]({SITE}/{name}/{slug}/{zh}) | [`{slug}/`]({slug}/) |"
        for slug, date, title, desc, zh in cfg["reports"]
    )
    return f"""# {cfg['title']}

{cfg['tagline']}

{cfg['tagline_zh']}

**Browse all reports:** {SITE}/{name}/

| Date | Report | 中文 | Folder |
|---|---|---|---|
{rows}

Each report lives in its own folder and is served by GitHub Pages at `{SITE}/{name}/<folder>/`.
The folders were merged in from their original standalone repositories with full commit history.
"""


for name, cfg in REPOS.items():
    d = BASE / name
    (d / "index.html").write_text(page(name, cfg), encoding="utf-8")
    (d / "README.md").write_text(readme(name, cfg), encoding="utf-8")
    (d / ".nojekyll").write_text("", encoding="utf-8")
    print("wrote", d)
