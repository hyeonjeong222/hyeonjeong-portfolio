# 김현정 · AI/AX 풀스택 개발자

[**포트폴리오 HTML**](output/김현정_포트폴리오.html) · [**이력서 PDF**](output/pdf/resume.pdf) · [GitHub 프로필](https://github.com/hyeonjeong222)

[![김현정의 포트폴리오 첫 화면](assets/portfolio-preview.png)](output/김현정_포트폴리오.html)

판매자가 여러 쇼핑몰을 오가며 리뷰를 확인하고 주문을 옮겨 적는 일을 줄이고 싶었습니다. **Review Desk**에서는 고객과의 대화를 반영한 답변 초안을 만들고, **송장 작업실**에서는 세 쇼핑몰의 주문을 한 번에 택배 접수 파일로 변환합니다.

> HTML 파일 페이지에서 **Download raw file** 버튼을 누른 뒤 저장한 파일을 브라우저로 열어 보세요. 사진과 이력서까지 한 파일에 담겨 있어 오프라인에서도 볼 수 있습니다.

## 프로젝트와 수상

| 프로젝트 | 활동 | 맡은 일과 프로젝트 기술 |
| --- | --- | --- |
| **WearHouse**<br>비공개 | 캡스톤 디자인 | 내 옷으로 코디를 추천하는 서비스 제안 · 사진에서 옷 영역 분리 및 대표색 추출 |
| **[Manualmind](https://github.com/hyeonjeong222/ai-project)** | 휴먼AI 부트캠프<br>**은상** | 사내 매뉴얼 검색 서비스 제안 · 프런트엔드 디자인을 제외한 구현 전반 참여<br><sub>Next.js · TypeScript · Supabase · pgvector</sub> |
| **[AI Bridge](https://github.com/jhoh-0v/AI-Bridge)** | 교내 해커톤<br>**동상** | 자신의 업무 파일로 ChatGPT 사용법을 익히는 학습 도우미 제안<br><sub>Electron · JavaScript · BM25</sub> |
| **[Review Desk](https://github.com/hyeonjeong222/teawest-review-desk)** | 개인 프로젝트 | 판매 채널 연동 · 리뷰와 문의 통합 · GPT 답변 초안 작성 및 등록<br><sub>Node.js · JavaScript · OpenAI API · Playwright</sub> |
| **[송장 작업실](https://github.com/hyeonjeong222/locallotte)** | 개인 프로젝트 | 주문 양식 변환 · 송장번호 연결 · 출력 파일과 원본 대조<br><sub>JavaScript · XLSX · Python</sub> |

## 팀에서 일하는 방식

계명대학교에서 컴퓨터공학을 전공하며 세 번의 팀 프로젝트에서 모두 주제를 제안했습니다. 네 명 안팎의 팀에서 의견이 갈리면 각자의 이유를 듣고 함께 우선순위를 정했습니다. 참여에 어려움을 겪는 팀원에게는 어디서 막혔는지 먼저 묻고, 이해한 부분부터 맡을 수 있게 역할을 조정했습니다.

## 오류를 발견하고 검증한 과정

두 개인 프로젝트에서 Codex로 자동 테스트를 실행했습니다. 아래 실행 화면에는 가상 리뷰와 주문을 사용했습니다.

### Review Desk · 초안을 고치는 동안 다른 답변이 등록되면

초안을 다듬는 도중 다른 사람이 답글을 등록하면, 이미 처리한 리뷰에 이전 초안이 남을 수 있습니다. AI가 문장을 다듬은 뒤 리뷰 상태를 다시 확인합니다. 답글이 이미 있으면 새 초안을 버리고, 문장 다듬기와 저장·전송을 분리했습니다.

**초안 다듬기 테스트 5개 통과** — 답변이 먼저 등록된 경우 결과를 폐기하고, 초안만 다듬은 경우 저장하거나 전송하지 않는지 확인했습니다.

<details>
<summary>리뷰 목록과 답글 편집 화면 · 가상 리뷰와 예시 답글 보기</summary>

![리뷰 목록과 답글 편집 화면 · 가상 리뷰와 예시 답글](assets/review-desk-draft.png)

</details>

### 송장 작업실 · 수취인 열을 확정할 수 있을 때만 출력

구매자와 수취인이 다를 때 열 순서만 보고 연락처를 옮기면 다른 사람에게 배송 안내가 갈 수 있습니다. 수취인 열을 제목으로 찾고, 구매자 연락처만 있거나 수취인 연락처 열이 중복되면 파일 다운로드를 막았습니다.

**주문 입력 테스트 7개 통과** — 네이버·쿠팡 파일의 열 순서 변경과 안내 시트, 연락처 중복을 검사했습니다. 별도로 세 쇼핑몰의 가상 주문 6건을 하나의 접수 엑셀로 변환했습니다.

<details>
<summary>롯데택배 접수 파일 미리보기 · 세 쇼핑몰의 가상 주문 6건 보기</summary>

![롯데택배 접수 파일 미리보기 · 세 쇼핑몰의 가상 주문 6건](assets/locallotte-orders.png)

</details>

---

<details>
<summary>포트폴리오를 로컬에서 열고 수정하는 방법</summary>

저장소를 내려받은 뒤 [index.html](index.html)을 브라우저에서 열면 됩니다. 별도 서버가 필요하지 않습니다.

| 수정할 내용 | 원본 파일 |
| --- | --- |
| 프로젝트, 기여 내용, 수상 내역 | [projects.js](projects.js) |
| 페이지 구성과 디자인 | [layout.html](scripts/layout.html) · [portfolio.css](portfolio.css) |
| 이력서 | [resume.html](scripts/resume.html) |
| README 소개와 구성 | [README.md.in](scripts/README.md.in) |

Python 3.10 이상과 Node.js가 설치된 환경에서 저장소 최상위 폴더를 기준으로 실행합니다.

```sh
# 웹 페이지, 단일 HTML 파일, README 갱신
python scripts/export_html.py

# 이력서 PDF까지 함께 갱신하려면 Python용 Playwright와 Chrome이 필요합니다.
python scripts/export_html.py --resume
```

</details>
