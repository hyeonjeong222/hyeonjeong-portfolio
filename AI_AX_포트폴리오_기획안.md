# 김현정 AI/AX 풀스택 개발 포트폴리오

[단일 HTML 포트폴리오 열기](output/김현정_포트폴리오.html) · [공개용 이력서 열기](output/pdf/resume.pdf) · [편집용 웹 페이지 열기](index.html) · [포트폴리오 PDF 열기](output/pdf/portfolio.pdf)

공개용 연락처는 GitHub다. 프로젝트 본문은 `projects.js`에서 수정하고, `python scripts/export_html.py --resume --portfolio`로 웹 페이지와 README, 이력서와 포트폴리오 PDF를 함께 갱신한다.

## 사례 순서와 개인 기여

| 순서 | 활동 | 프로젝트 | 반영한 기여 |
| --- | --- | --- | --- |
| 1 | 개인 | [송장 작업실](https://github.com/hyeonjeong222/locallotte) | 주문 양식 변환, 송장번호 연결, 수취인 열 검증과 현장 직원 사용 사례 |
| 2 | 개인 | [Review Desk](https://github.com/hyeonjeong222/teawest-review-desk) | 통합 리뷰 목록과 직접 답글 작성 → AI 초안 제안 → 판매자가 쓴 답글 다듬기 |
| 3 | 캡스톤 디자인 · 팀 | [WearHouse](https://github.com/jhoh-0v/wearhouse-public) · 내 옷으로 코디 추천 | 주제 제안, 사진에서 옷 영역 분리, 픽셀별 색의 통계로 대표색 추출 방식 변경 |
| 4 | 휴먼AI 부트캠프 · 팀 · 교내 은상 | [Manualmind](https://github.com/hyeonjeong222/ai-project) | 주제 제안, 프런트엔드 디자인을 제외한 구현 전반 참여, 관리자 파일 업로드와 DB 문자 처리 문제 수정 |
| 5 | 교내 해커톤 · 팀 · 동상 | [AI Bridge](https://github.com/jhoh-0v/AI-Bridge) | 학습 도구 제안, ChatGPT 화면에 화살표를 띄우고 마우스를 가져가면 설명하는 안내 방식 설계 |

송장 작업실을 현업에서 써 본 직원은 여러 엑셀 파일을 열어 반복 작업하던 것과 달리, 주문 파일을 업로드하면 접수 파일이 나와 편했다고 했다. 시간 절감량과 실제 처리 건수는 측정값이 없으므로 사용 후기와 가상 주문 6건의 검증 기록을 구분한다.

## 다음 편집에 쓸 메모

기억나는 항목부터 짧게 적으면 된다. 성과 수치는 어떤 조건에서 측정했는지 함께 기록한다.

- **WearHouse** — 기간 / 팀 인원 / 같은 옷 사진을 두 방식으로 비교한 기록이 있다면 추가
- **Manualmind** — 기간 / 팀 인원 / 관리자 파일 업로드 실패와 DB 문자 오류의 재현 조건이나 수정 기록
- **AI Bridge** — 해커톤 기간 / 팀 인원 / 주제를 제안한 계기 / 직접 맡은 화면·개발·발표 / 심사 피드백
- **Review Desk** — 실제 리뷰 한 건에 걸린 전후 시간
- **송장 작업실** — 보통 한 번에 다루는 주문 수 / 수작업에서 자주 생긴 오류와 개선 사례 / 가상 주문으로 만든 전후 엑셀 예시
- **프로필** — 지원 분야나 채용 공고 / 공개 가능한 데모 링크

## 본문에 사용한 검증 자료

- WearHouse의 `DominantColorExtractor.extract`를 프로젝트 합성 샘플 원본 4장에 직접 실행했다. 네이비 셔츠는 navy, 버건디 니트는 burgundy, 카키 바지는 brown, 분홍 카디건은 gray였다. UI에 표시한 이미지는 원본의 축소본이다. 결과의 범위는 의상 검출을 거치기 전의 색상 추출 단계다.
- Review Desk의 `tests/draft-refinement.test.js`에서 초안 다듬기 테스트 5개가 통과했다.
- 송장 작업실의 `tests/order-shipping.test.cjs`에서 주문 입력과 배송 정보 매핑 테스트 7개가 통과했다.
- [Review Desk 화면](assets/review-desk-draft.png)은 가상 리뷰와 예시 답글로, [송장 작업실 화면](assets/locallotte-orders.png)은 세 쇼핑몰의 가상 주문 6건으로 캡처했다.

<details>
<summary>포트폴리오 이미지 제작 기록</summary>

PDF 표지와 다섯 프로젝트 카드에 내장 이미지 생성 도구를 사용했다. [PDF 표지 이미지](assets/studio-computer.jpg)와 [프로젝트별 이미지](assets)는 포트폴리오용 콘셉트 아트다. WearHouse 상세 하단의 네 검증 사진은 프로젝트 샘플에서 가져왔다.

**웹 소개 일러스트 생성 프롬프트**

초기 시안에서는 내장 이미지 생성 도구로 우주복을 입은 고양이를 제작했다. 최종 페이지에는 [프로필 사진](assets/profile.jpg)을 사용했다.

Square 1:1 original stylized 3D illustration for a Korean developer's About profile avatar. A charming ivory cat astronaut in a mint-and-ivory space suit waves one raised paw on the viewer's right with tiny pink paw pads. Round clear bubble helmet with a narrow teal rim and small dark navy ear pieces, both little pointed ears clearly inside the dome. The cat's friendly face is the focus, warm cream fur, two black bead eyes with tiny glints, a tiny smiling mouth and short whiskers. Tactile, finely crafted designer figure, soft matte surfaces, clean sculpted forms and subtle glass reflections. Art-directed soft studio lighting from above left. Solid rich turquoise-mint background with two small ivory four-point star sparkles. Straight-on medium close up, head and upper body, centered slightly below the middle, big face readable as a small avatar. Compose for a circular crop, keep the raised paw, ears and helmet well inside a centered circle with generous breathing room above. Leave the upper left corner clear for an existing label. Full bleed square artwork. No painted border, lettering, logos, computers or watermarks.

**PDF 표지 생성 프롬프트**

Use case: product-mockup. Create a premium landscape 4:3 editorial still-life photograph to illustrate a Korean AI/full stack developer portfolio. A beautifully art-directed translucent cobalt-blue late-1990s CRT desktop computer with a rounded cube case, visible internal circuitry, blue screen with tiny pale icy simple pixel cursor >_ centered and no other text, chunky off-white mechanical keyboard in front, clear blue wired mouse and casually looping blue coiled cable. Original unbranded hardware design. Single cohesive physical still life, front left three-quarter view, arranged on a seamless pale periwinkle-blue studio floor and matching backdrop, tactile soft shadows, upper left key light, truly convincing materials, subtle fine-grained print texture. Monitor occupies central-right and keyboard in foreground, comfortably include the entire computer, keyboard and mouse with room on every side. Crisp high-end Japanese industrial design magazine photography. No people, no brand logos, no border, no typography except tiny screen cursor, no watermarks, no artificial HUD overlay, no other objects. The page copy is outside the picture. The monitor should have a light stone gray front bezel and deep blue translucent side and shell, with electric ultramarine accents.

**프로젝트 카드 생성 프롬프트**

A precise 3-column by 2-row contact sheet of six different concept still life photographs for a developer's portfolio, uniform rectangular panels locked to exact thirds x halves, each panel touching its neighbors edge to edge, NO gutters, NO text, no letters, no logos anywhere. Canvas 3:2 landscape. Each cell is square and all of its objects are fully contained inside the cell with generous negative space at top and bottom so a centered widescreen crop will show the objects clearly. All six are premium sculptural product photography, slight film grain, hard clean soft-edged shadows, seamless monochrome pastel backgrounds, interesting editorial art direction, front three-quarter view. TOP LEFT: one beautiful forest-green bomber jacket on a wooden hanger floating slightly above a muted sage mint backdrop with soft shadow, authentic rich nylon fabric, centered. TOP MIDDLE: two tangible, thick plum-colored and ivory printed employee handbook binders stacked and partly fanned horizontally on a dusty lavender backdrop, no printed words, index tabs and fine page edges visible, editorial stationery shot. TOP RIGHT: three glossy cobalt large computer keyboard keycaps arranged in a diagonal over sky blue background with small white right-arrow glyph only on one key. BOTTOM LEFT: a pair of thick sculptural lacquered coral and ivory chat bubbles in dialogue on a pale peach studio background, pleasant geometric forms, clear shadows. BOTTOM MIDDLE: a single authentic closed kraft shipping box, orange packing tape and a blank white address label with a simple black barcode on side, isolated on a pale butter yellow background. BOTTOM RIGHT: a single blank cobalt diskette on powder blue matching the series. All images should feel tangible, elegant, not plastic vector illustrations or interfaces. Precise rectangular grid, equal size cells with no borders.

</details>
