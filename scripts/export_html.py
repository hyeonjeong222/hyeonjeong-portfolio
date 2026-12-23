"""Render the offline portfolio, README and printable PDFs."""
import base64
import json
import subprocess
import sys
from html import escape as esc
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
OUTPUT = ROOT / "output"
RESUME = OUTPUT / "pdf/resume.pdf"
PORTFOLIO = OUTPUT / "pdf/portfolio.pdf"
GITHUB = "https://github.com/hyeonjeong222"
SITE = "https://kimhyeonjeong.vercel.app/"
SCHOOL = "계명대학교"
ROLE = "백엔드 개발자"
CASES_LABEL = "고도화·검증 기록"
MEDIA_TYPES = {".jpg": "image/jpeg", ".png": "image/png", ".svg": "image/svg+xml",
               ".woff2": "font/woff2", ".pdf": "application/pdf"}

data = (ROOT / "projects.js").read_text(encoding="utf-8")
projects = json.loads(subprocess.check_output(
    ["node", "-e", data + ";console.log(JSON.stringify(portfolioProjects))"], encoding="utf-8"))


def template(name):
    return Template((ROOT / "scripts" / name).read_text(encoding="utf-8"))


def data_uri(path):
    return f"data:{MEDIA_TYPES[path.suffix]};base64," + base64.b64encode(path.read_bytes()).decode()


def embed_assets(html):
    for path in ASSETS.iterdir():
        reference = f'"assets/{path.name}"'
        if path.suffix in MEDIA_TYPES and reference in html:
            html = html.replace(reference, f'"{data_uri(path)}"')
    return html


def activity(p):
    label = p["activity"] + (" · 팀 프로젝트" if p["team"] else " · 개인 프로젝트")
    return label + (" · " + p["award"] if "award" in p else "")


def stage_list(p):
    rows = []
    for stage, title, body in p["stages"]:
        attr = ' class="maintenance-stage"' if stage == "보수" and "maintenance" in p else ""
        rows.append(f'<div{attr}><dt>{esc(stage)}</dt><dd><strong>{esc(title)}</strong><p>{esc(body)}</p></dd></div>')
    return f'<dl class="stages">{"".join(rows)}</dl>'


def samples(p):
    if "samples" not in p:
        return ""
    items = "".join(
        f'<figure><img src="assets/sample-{file}.jpg" alt="" width="180" height="180">'
        f'<figcaption>{esc(name)} → {esc(color)}</figcaption></figure>'
        for file, name, color in p["samples"]
    )
    return f'<div class="sample-set"><h4>합성 샘플의 대표색 추출 결과</h4><div class="samples">{items}</div></div>'


def public_link(url, label, classes="external"):
    return (f'<a class="{classes}" href="{esc(url)}" target="_blank" rel="noopener noreferrer">'
            f'{esc(label)} <svg aria-hidden="true"><use href="#arrow"/></svg></a>')


def repo_link(p):
    if p.get("privateRepo"):
        return '<span class="repo">GitHub 저장소 (비공개)</span>'
    return public_link(p["repo"], "GitHub 저장소", "repo external")


def project_card(p):
    tags = "".join(f'<li>{esc(item)}</li>' for item in p["stack"])
    actions = []
    heading_id = ""
    if "maintenance" in p:
        actions.append(f'<a class="case-link" href="#case-{p["id"]}">{CASES_LABEL} <span aria-hidden="true">↓</span></a>')
    else:
        # Older copies of the portfolio PDF link to these projects through their case IDs.
        heading_id = f' id="case-{p["id"]}"'
    if "source" in p and "screenshot" not in p:
        actions.append(public_link(p["source"], p["sourceLabel"]))
    actions.append(repo_link(p))
    return f'''        <article class="project" tabindex="-1" id="{p['id']}">
          <h3 class="stamp"{heading_id}>{esc(p['name'])}</h3>
          <div class="overview">
            <img src="assets/{p['id']}.jpg" alt="" width="360" height="360" loading="lazy">
            <div>
              <p class="meta">{esc(activity(p))}</p>
              <h4>{esc(p['title'])}</h4>
              <p class="contrib"><strong>내가 맡은 일</strong>{esc(p['role'])}</p>
              <ul class="tags" aria-label="프로젝트에 사용한 기술">{tags}</ul>
            </div>
          </div>
          {stage_list(p)}{samples(p)}
          <div class="more">{"".join(actions)}</div>
        </article>'''


def case_card(p):
    record = p["maintenance"]
    visual = ""
    if "screenshot" in p:
        visual = f'''<figure class="case-screen">
              <button class="zoom" aria-label="{esc(p['name'])} 화면 확대" aria-haspopup="dialog">
                <img src="assets/{p['screenshot']}" width="{p['screenSize'][0]}" height="{p['screenSize'][1]}" alt="{esc(p['caption'])}" loading="lazy">
                <span aria-hidden="true">＋ 확대</span>
              </button>
              <figcaption>{esc(p['caption'])}</figcaption>
            </figure>'''
    proof_link = public_link(p["source"], p["sourceLabel"])
    return f'''        <article class="case" id="case-{p['id']}">
          <div class="case-story">
            <a class="case-name" href="#{p['id']}">{esc(p['name'])} <span aria-hidden="true">↑</span></a>
            <h3>{esc(record['title'])}</h3>
            <div class="case-before">
              <h4>처음 만든 기능</h4>
              <p>{esc(record['before'])}</p>
            </div>
            <div class="case-change">
              <h4>내가 개선한 부분</h4>
              <p>{esc(record['change'])}</p>
            </div>
          </div>
          <div class="case-proof">
            <h4>{esc(record['evidenceLabel'])}</h4>
            <p>{esc(record['evidence'])}</p>
            {visual}{proof_link}
          </div>
        </article>'''


def team_activity(p):
    award = (f'<span class="award"><svg aria-hidden="true"><use href="#medal"/></svg>{esc(p["award"])}</span>'
             if "award" in p else "")
    return f'''            <a href="#{p['id']}">
              <span><strong>{esc(p['name'])}</strong><span>{esc(p['activity'])}</span></span>
              {award}<svg aria-hidden="true"><use href="#arrow"/></svg>
            </a>'''


def resume_html():
    rows = []
    for p in projects:
        label = p["activity"] if p["team"] else "개인 프로젝트"
        if "award" in p:
            label += " · " + ("" if "교내" in label else "교내 ") + p["award"]
        title = esc(p["name"])
        if not p.get("privateRepo"):
            title = f'<a href="{esc(p["repo"])}">{title}</a>'
        rows.append(f'<article><div><h3>{title}</h3><small>{esc(label)}</small></div>'
                    f'<div><p>{esc(p["resume"])}</p><small>{esc(" · ".join(p["stack"]))}</small></div></article>')
    return template("resume.html").substitute(
        github=GITHUB, site=SITE, school=SCHOOL, role=ROLE, projects="".join(rows),
        photo=data_uri(ASSETS / "profile.jpg"), font=data_uri(ASSETS / "montserrat-latin.woff2"))


def portfolio_html():
    pages = []
    contents = []
    for number, p in enumerate(projects, start=2):
        contents.append(f'<li><a href="#{p["id"]}">{esc(p["name"])}</a><span>{esc(p["title"])}</span><b>{number:02}</b></li>')
        evidence = samples(p)
        if "screenshot" in p:
            evidence = (f'<figure class="execution"><img src="assets/{p["screenshot"]}" alt="">'
                        f'<figcaption><strong>{esc(p["maintenance"]["evidenceLabel"])}</strong>'
                        f'{esc(p["maintenance"]["evidence"])}</figcaption></figure>')
        links = []
        if "maintenance" in p:
            links.append(f'<a href="{SITE}#case-{p["id"]}">{CASES_LABEL}</a>')
        if "source" in p:
            links.append(f'<a href="{esc(p["source"])}">{esc(p["sourceLabel"])}</a>')
        links.append('GitHub 저장소 (비공개)' if p.get("privateRepo") else f'<a href="{esc(p["repo"])}">GitHub 저장소</a>')
        pages.append(f'''<section class="sheet" id="{p['id']}">
          <header><b>김현정</b><span>{ROLE} 포트폴리오</span></header>
          <div class="intro"><div><p class="meta">{esc(activity(p))}</p><h1>{esc(p['name'])}</h1>
          <h2>{esc(p['title'])}</h2></div><img src="assets/{p['id']}.jpg" alt=""></div>
          <aside class="role"><b>내가 맡은 일</b><p>{esc(p['role'])}</p></aside>
          {stage_list(p)}{evidence}
          <div class="resources"><p>{esc(" · ".join(p['stack']))}</p><p>{" · ".join(links)}</p></div>
          <footer><span>김현정 · 프로젝트</span><b>{number:02}</b></footer></section>''')
    return embed_assets(template("portfolio-print.html").substitute(
        github=GITHUB, site=SITE, role=ROLE, contents="".join(contents), pages="".join(pages)))


def write_pdfs(*, resume, portfolio):
    from playwright.sync_api import sync_playwright

    RESUME.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel="chrome")
        page = browser.new_page(offline=True)
        for enabled, render, path in [(resume, resume_html, RESUME), (portfolio, portfolio_html, PORTFOLIO)]:
            if enabled:
                page.set_content(render())
                page.evaluate("document.fonts.ready")
                page.evaluate("Promise.all(Array.from(document.images, image => image.decode()))")
                page.pdf(path=path, format="A4", print_background=True, prefer_css_page_size=True)
        browser.close()


def readme_project(p):
    lines = [f'### {p["name"]} · {p["title"]}', '', activity(p), '', f'**내가 맡은 일**　{p["role"]}', '']
    for stage, title, body in p["stages"]:
        lines.append(f'- **{stage} · {title}**　{body}')
    if "screenshot" in p:
        lines.extend(['', '<details>', f'<summary>{p["caption"]} 보기</summary>', '',
                      f'![{p["caption"]}](assets/{p["screenshot"]})', '', '</details>'])
    links = ['GitHub 저장소 (비공개)' if p.get("privateRepo") else f'[GitHub 저장소]({p["repo"]})']
    if "source" in p:
        links.append(f'[{p["sourceLabel"]}]({p["source"]})')
    lines.extend(['', ' · '.join(links)])
    return '\n'.join(lines)


def main():
    rebuild_resume = "--resume" in sys.argv or not RESUME.is_file()
    rebuild_portfolio = "--portfolio" in sys.argv or not PORTFOLIO.is_file()
    if rebuild_resume or rebuild_portfolio:
        write_pdfs(resume=rebuild_resume, portfolio=rebuild_portfolio)

    headline = '''<span class="headline">
          <span class="name">KIM <span>HYEON</span><span>JEONG</span></span>
          <span class="job"><span class="specialty">BACKEND</span> DEVELOPER</span>
        </span>'''
    # The deployed page is a separately maintained, self-contained HTML file.
    # Reuse its introduction, skill cards and navigation styling in the offline edition.
    web = (ROOT / "index.html").read_text(encoding="utf-8")
    def web_block(start, end):
        pos = web.index(start) + len(start)
        return web[pos:web.index(end, pos)].strip()

    page = template("layout.html").substitute(
        about=web_block("<!-- about:start -->", "<!-- about:end -->"),
        skills=web_block("<!-- skills:start -->", "<!-- skills:end -->"),
        skills_css=web_block('<style id="skills-and-jumps">', "</style>"),
        headline=headline, github=GITHUB, site=SITE, school=SCHOOL, role=ROLE, cases_label=CASES_LABEL,
        resume=data_uri(RESUME),
        projects="\n".join(project_card(p) for p in projects),
        project_index="".join(f'<li><a href="#{p["id"]}">{esc(p["name"])}</a></li>' for p in projects),
        activities="\n".join(team_activity(p) for p in projects if p["team"]),
        cases="\n".join(case_card(p) for p in projects if "maintenance" in p))
    readme = template("README.md.in").substitute(
        github=GITHUB, site=SITE, school=SCHOOL, role=ROLE, cases_label=CASES_LABEL,
        projects="\n\n".join(readme_project(p) for p in projects))
    (ROOT / "README.md").write_text(readme, encoding="utf-8", newline="\n")

    styles = (ROOT / "portfolio.css").read_text(encoding="utf-8")
    page = page.replace('<link rel="stylesheet" href="portfolio.css">', f"<style>{styles}</style>")
    page = embed_assets(page).replace('href="output/pdf/portfolio.pdf"', f'href="{data_uri(PORTFOLIO)}"')
    license_text = (ASSETS / "montserrat-OFL.txt").read_text(encoding="utf-8")
    page = page.replace("</head>", f"<!--\n{license_text}\n-->\n</head>")
    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT / "김현정_포트폴리오.html").write_text(page, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
