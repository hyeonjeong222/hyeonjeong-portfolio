"""Render the static portfolio, portable HTML and GitHub README from projects.js."""
import base64
import json
import subprocess
from html import escape as esc
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
data = (ROOT / "projects.js").read_text(encoding="utf-8")
projects = json.loads(subprocess.check_output(["node", "-e", data + ";console.log(JSON.stringify(portfolioProjects))"], encoding="utf-8"))
profile = "세 팀 프로젝트의 주제를 제안했습니다. WearHouse에서는 의상과 대표색 추출을 맡았고, 개인 프로젝트로는 판매자의 리뷰 응대와 송장 파일 처리를 자동화했습니다."
parts = []
markdown = ["# 포트폴리오", "## 김현정 · AI/AX 풀스택 개발자", profile, "[GitHub 프로필](https://github.com/hyeonjeong222)"]
for p in projects:
    team = "팀 프로젝트" if p["team"] else "개인 프로젝트"
    steps = "".join(f'<li><strong>{esc(a)}</strong><p>{esc(b)}</p></li>' for a,b in p["steps"])
    samples = "".join(f'<figure><img src="assets/sample-{file}.jpg" alt=""><figcaption>{esc(name)} → {esc(color)}</figcaption></figure>' for file,name,color in p.get("samples",[]))
    link = "GitHub 저장소 (비공개)" if p.get("privateRepo") else "GitHub 저장소"
    parts.append(f'''<article class="project" id="{p['id']}"><div class="top"><img src="assets/{p['id']}.jpg" alt=""><div><span class="meta">{p['activity']} · {team}</span><h3>{p['name']}</h3><p>{p['title']}</p></div></div>
<div class="content"><p>{p['description']}</p><p class="contrib"><strong>내가 맡은 일</strong><br>{p['role']}</p><div class="tags">{' · '.join(p['stack'])}</div>
<h4>{p['question']}</h4><p>{p['answer']}</p><h4>서비스 흐름</h4><ol class="flow">{steps}</ol><h4>{p['focusTitle']}</h4><p>{p['focus']}</p><div class="samples">{samples}</div><a href="{p['repo']}">{link} ↗</a></div></article>''')
    if p.get("privateRepo"):
        markdown.extend([f"## {p['name']} · {p['activity']} ({team})", "**내가 맡은 일**  \n"+p["role"], f"[{link}]({p['repo']})"])
        continue
    markdown.extend([f"## {p['name']} · {p['activity']} ({team})",p["description"],"**내가 맡은 일**  \n"+p["role"],"**프로젝트 기술**  \n"+" · ".join(p["stack"]),f"### {p['question']}",p["answer"],"### 서비스 흐름","\n".join(f"{i}. **{a}** — {b}" for i,(a,b) in enumerate(p["steps"],1)),f"### {p['focusTitle']}",p["focus"]])
    if p.get("samples"):
        markdown.append("| 샘플 | 대표색 출력 |\n| --- | --- |\n"+"\n".join(f"| {name} | {color} |" for _,name,color in p["samples"]))
    markdown.append(f"[{link}]({p['repo']})")

page = f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>김현정 | AI/AX 개발 포트폴리오</title><link rel="stylesheet" href="portfolio.css"></head><body>
<header><strong>김현정 · Portfolio</strong><nav aria-label="주 메뉴"><a href="#projects">프로젝트</a><a href="#about">소개</a><a href="https://github.com/hyeonjeong222">GitHub ↗</a></nav></header><main>
<section class="hero"><div><p class="role">AI/AX Full-stack Developer</p><h1>안녕하세요,<br><em>김현정</em>입니다.</h1><p class="intro">옷 사진에서 색상을 읽고, 사내 문서에서 답을 찾습니다. AI를 실제 업무에 연결하는 서비스를 만듭니다.</p></div><img src="assets/studio-computer.jpg" alt=""></section>
<section id="projects"><h2 class="section-title">프로젝트</h2>{''.join(parts)}</section><section class="about" id="about"><h2 class="section-title">개발자 소개</h2><p>{profile}</p></section></main><footer>김현정 · AI/AX 개발 포트폴리오<a href="https://github.com/hyeonjeong222">GitHub ↗</a></footer></body></html>'''
(ROOT / "index.html").write_text(page,encoding="utf-8")
(ROOT / "README.md").write_text("\n\n".join(markdown)+"\n",encoding="utf-8")
page = page.replace('<link rel="stylesheet" href="portfolio.css">',"<style>"+(ROOT/"portfolio.css").read_text(encoding="utf-8")+"</style>")
for path in (ROOT/"assets").glob("*.jpg"):
    page = page.replace(f'src="assets/{path.name}"','src="data:image/jpeg;base64,'+base64.b64encode(path.read_bytes()).decode()+"\"")
(ROOT/"output"/"김현정_포트폴리오.html").write_text(page,encoding="utf-8")

