"""Render the static portfolio, portable HTML and GitHub README from projects.js."""
import base64
import json
import subprocess
import sys
from html import escape as esc
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parents[1]
data = (ROOT / "projects.js").read_text(encoding="utf-8")
projects = json.loads(subprocess.check_output(["node", "-e", data + ";console.log(JSON.stringify(portfolioProjects))"], encoding="utf-8"))
github = "https://github.com/hyeonjeong222"
school = "계명대학교"
resume_path = ROOT / "output/pdf/resume.pdf"
parts = []
activities = []
cases = []
readme_rows = []
readme_cases = []
for p in projects:
    team = "팀 프로젝트" if p["team"] else "개인 프로젝트"
    tags = "".join(f'<li>{esc(item)}</li>' for item in p["stack"])
    steps = "".join(f'<li><strong>{esc(a)}</strong><p>{esc(b)}</p></li>' for a, b in p["steps"])
    samples = "".join(
        f'<figure><img src="assets/sample-{file}.jpg" alt="" loading="lazy">'
        f'<figcaption>{esc(name)} → {esc(color)}</figcaption></figure>'
        for file, name, color in p.get("samples", [])
    )
    if samples:
        samples = f'\n              <div class="samples">{samples}</div>'
    if p.get("privateRepo"):
        repo_action = '<span class="repo">GitHub 저장소 (비공개)</span>'
    else:
        repo_action = (
            f'<a class="repo external" href="{esc(p["repo"])}" target="_blank" rel="noopener noreferrer">'
            'GitHub 저장소 <svg aria-hidden="true"><use href="#arrow"/></svg></a>'
        )
    award = ""
    if p.get("award"):
        award = f'<span class="award"><svg aria-hidden="true"><use href="#medal"/></svg>{esc(p["award"])}</span>'
    if p["team"]:
        activities.append(f'''            <a href="#{p['id']}">
              <span><strong>{esc(p['name'])}</strong><span>{esc(p['activity'])}</span></span>
              {award}<svg aria-hidden="true"><use href="#arrow"/></svg>
            </a>''')
    focus = f"<h4>{esc(p['focusTitle'])}</h4>\n              <p>{esc(p['focus'])}</p>{samples}"
    case_link = ""
    if p.get("screenshot"):
        case_link = f'<a class="case-link" href="#case-{p["id"]}">실행 화면과 문제 해결 과정 <span aria-hidden="true">↓</span></a>'
        focus = f"<h4>사용과 개선</h4>\n              <p>{esc(p['result'])}</p>"
        cases.append(f'''        <article class="case" id="case-{p['id']}">
          <div>
            <a class="case-name" href="#{p['id']}">{esc(p['name'])} <span aria-hidden="true">↑</span></a>
            <h3>{esc(p['focusTitle'])}</h3>
            <dl>
              <dt>문제</dt><dd>{esc(p['issue'])}</dd>
              <dt>해결</dt><dd>{esc(p['fix'])}</dd>
              <dt>검증</dt><dd><strong>{esc(p['check'])}</strong>{esc(p['evidence'])}</dd>
            </dl>
          </div>
          <figure>
            <button class="zoom" aria-label="{esc(p['name'])} 화면 확대" aria-haspopup="dialog">
              <img src="assets/{p['screenshot']}" width="{p['screenSize'][0]}" height="{p['screenSize'][1]}" alt="{esc(p['caption'])}" loading="lazy">
              <span aria-hidden="true">＋ 확대</span>
            </button>
            <figcaption>{esc(p['caption'])}</figcaption>
          </figure>
        </article>''')
    parts.append(f'''        <article class="project" id="{p['id']}">
          <h3 class="stamp">{esc(p['name'])}</h3>
          <div class="overview">
            <img src="assets/{p['id']}.jpg" alt="" loading="lazy">
            <div>
              <p class="meta">{esc(p['activity'])} · {team}{award}</p>
              <h4>{esc(p['title'])}</h4>
              <p>{esc(p['description'])}</p>
              <ul class="tags" aria-label="프로젝트 기술">{tags}</ul>
              <p class="contrib"><strong>내가 맡은 일</strong>{esc(p['role'])}</p>{case_link}
            </div>
          </div>
          <div class="more">
            {repo_action}
            <details>
              <summary><span>상세 보기</span><span>상세 접기</span></summary>
              <h4>{esc(p['question'])}</h4>
              <p>{esc(p['answer'])}</p>
              <h4>서비스 흐름</h4>
              <ol class="flow">{steps}</ol>
              {focus}
            </details>
          </div>
        </article>''')
    activity = p["activity"] if p["team"] else "개인 프로젝트"
    if p.get("award"):
        activity += f"<br>**{p['award']}**"
    if p.get("privateRepo"):
        name = f"**{p['name']}**<br>비공개"
        contribution = p["cardRole"]
    else:
        name = f"**[{p['name']}]({p['repo']})**"
        contribution = f'{p["cardRole"]}<br><sub>{" · ".join(p["stack"])}</sub>'
    readme_rows.append(f"| {name} | {activity} | {contribution} |")
    if p.get("screenshot"):
        readme_cases.append(f"""### {p['name']} · {p['focusTitle']}

{p['issue']} {p['fix']}

**{p['check']}** — {p['evidence']}

<details>
<summary>{p['caption']} 보기</summary>

![{p['caption']}](assets/{p['screenshot']})

</details>""")

headline = '''<span class="headline">
          <span class="name">KIM <span>HYEON</span><span>JEONG</span></span>
          <span class="job"><span class="specialty">AI/AX</span> DEVELOPER</span>
        </span>'''
def data_uri(path, mime):
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def export_resume():
    """Regenerate the public PDF with python scripts/export_html.py --resume."""
    from playwright.sync_api import sync_playwright

    template = Template((ROOT / "scripts/resume.html").read_text(encoding="utf-8"))
    rows = []
    for p in projects:
        label = p["activity"] if p["team"] else "개인 프로젝트"
        if p.get("award"):
            label += " · " + ("" if "교내" in label else "교내 ") + p["award"]
        title = esc(p["name"])
        if not p.get("privateRepo"):
            title = f'<a href="{esc(p["repo"])}">{title}</a>'
        rows.append(f'<article><div><h3>{title}</h3><small>{esc(label)}</small></div>'
                    f'<div><p>{esc(p["resume"])}</p><small>{esc(" · ".join(p["stack"]))}</small></div></article>')
    html = template.substitute(
        github=github, school=school, projects="".join(rows),
        photo=data_uri(ROOT / "assets/profile.jpg", "image/jpeg"),
        font=data_uri(ROOT / "assets/montserrat-latin.woff2", "font/woff2"),
    )
    resume_path.parent.mkdir(exist_ok=True, parents=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel="chrome")
        tab = browser.new_page(offline=True)
        tab.set_content(html)
        tab.evaluate("document.fonts.ready")
        tab.pdf(path=resume_path, format="A4", print_background=True)
        browser.close()


if "--resume" in sys.argv or not resume_path.is_file():
    export_resume()
layout = Template((ROOT / "scripts/layout.html").read_text(encoding="utf-8"))
# Local file links can open the PDF viewer instead of honoring the download attribute.
page = layout.substitute(headline=headline, projects="\n".join(parts), github=github, school=school,
                         resume=data_uri(resume_path, "application/pdf"),
                         activities="\n".join(activities), cases="\n".join(cases))
(ROOT / "index.html").write_text(page, encoding="utf-8", newline="\n")
readme = Template((ROOT / "scripts/README.md.in").read_text(encoding="utf-8"))
(ROOT / "README.md").write_text(
    readme.substitute(github=github, school=school, rows="\n".join(readme_rows),
                      cases="\n\n".join(readme_cases)),
    encoding="utf-8", newline="\n",
)

# Keep the portable copy independent of the assets folder and network access.
styles = (ROOT / "portfolio.css").read_text(encoding="utf-8")
page = page.replace('<link rel="stylesheet" href="portfolio.css">', f"<style>{styles}</style>")
media_types = {".jpg": "image/jpeg", ".png": "image/png", ".svg": "image/svg+xml", ".woff2": "font/woff2"}
for path in (ROOT / "assets").iterdir():
    mime = media_types.get(path.suffix)
    if mime and f'"assets/{path.name}"' in page:
        page = page.replace(f'"assets/{path.name}"', f'"{data_uri(path, mime)}"')
license_text = (ROOT / "assets/montserrat-OFL.txt").read_text(encoding="utf-8")
page = page.replace("</head>", f"<!--\n{license_text}\n-->\n</head>")
(ROOT / "output").mkdir(exist_ok=True)
(ROOT / "output/김현정_포트폴리오.html").write_text(page, encoding="utf-8", newline="\n")

