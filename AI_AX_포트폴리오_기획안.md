# 김현정 AI/AX 풀스택 개발 포트폴리오

[단일 HTML 포트폴리오 열기](output/김현정_포트폴리오.html) · [편집용 웹 페이지 열기](index.html) · [제출용 PDF 열기](output/pdf/portfolio.pdf)

## 사례 순서와 개인 기여

| 순서 | 활동 | 프로젝트 | 반영한 기여 |
| --- | --- | --- | --- |
| 1 | 캡스톤 디자인 · 팀 | [WearHouse](https://github.com/jhoh-0v/wearhouse) | 주제 제안, 의상 영역 추출, 의상 대표색 추출 |
| 2 | 휴먼AI 부트캠프 · 팀 | [Manualmind](https://github.com/hyeonjeong222/ai-project) | 주제 제안, 프런트엔드 디자인을 제외한 서비스 구현 전반에 참여 |
| 3 | 교내 해커톤 · 팀 | [AI Bridge](https://github.com/jhoh-0v/AI-Bridge) | 주제 제안 |
| 4 | 개인 | [Review Desk](https://github.com/hyeonjeong222/teawest-review-desk) | 판매 채널 연동, 리뷰·문의 관리, GPT 초안 작성·확인·등록 |
| 5 | 개인 | [송장 작업실](https://github.com/hyeonjeong222/locallotte) | 주문 파일 파싱, 양식 변환, 송장 연결과 재검증 |

## 다음 편집에 쓸 메모

기억나는 항목부터 짧게 적으면 된다. 성과 수치는 어떤 조건에서 측정했는지 함께 기록한다.

- **WearHouse** — 기간 / 팀 인원 / 의상이나 색상을 잘못 추출했던 사진 한 장 / 당시 바꾼 점과 결과
- **Manualmind** — 기간 / 팀 인원 / 직접 구현한 기능 중 설명할 수 있는 두 가지 / 팀원이 맡은 범위
- **AI Bridge** — 해커톤 기간 / 팀 인원 / 주제를 제안한 계기 / 직접 맡은 화면·개발·발표 / 수상 또는 심사 피드백이 있다면 그 내용
- **Review Desk** — 누가 어떤 업무에 사용하는지 / 실제 리뷰 한 건에 걸린 전후 시간이나 사용자 의견 / 공개 가능한 화면
- **송장 작업실** — 보통 한 번에 다루는 주문 수 / 수작업에서 자주 생긴 오류와 개선 사례 / 가상 주문으로 만든 전후 엑셀 예시
- **프로필** — 공개하고 싶은 이메일 / 지원 분야나 채용 공고 / 공개 가능한 데모 링크

## 본문에 사용한 검증 자료

- WearHouse의 `DominantColorExtractor.extract`를 프로젝트 합성 샘플 원본 4장에 직접 실행했다. 네이비 셔츠는 navy, 버건디 니트는 burgundy, 카키 바지는 brown, 분홍 카디건은 gray였다. UI에 표시한 이미지는 원본의 축소본이다. 결과의 범위는 의상 검출을 거치기 전의 색상 추출 단계다.
- Review Desk의 `tests/draft-refinement.test.js`에서 초안 다듬기 테스트 5개가 통과했다.
- 송장 작업실의 `tests/order-shipping.test.cjs`에서 주문 입력과 배송 정보 매핑 테스트 7개가 통과했다.

<details>
<summary>표지 이미지 제작 기록</summary>

PDF 표지와 다섯 프로젝트 카드에 내장 이미지 생성 도구를 사용했다. [PDF 표지 이미지](assets/studio-computer.jpg)와 [프로젝트별 이미지](assets)는 포트폴리오용 콘셉트 아트다. WearHouse 상세 하단의 네 검증 사진은 프로젝트 샘플에서 가져왔다.

**PDF 표지 생성 프롬프트**

Use case: product-mockup. Create a premium landscape 4:3 editorial still-life photograph to illustrate a Korean AI/full stack developer portfolio. A beautifully art-directed translucent cobalt-blue late-1990s CRT desktop computer with a rounded cube case, visible internal circuitry, blue screen with tiny pale icy simple pixel cursor >_ centered and no other text, chunky off-white mechanical keyboard in front, clear blue wired mouse and casually looping blue coiled cable. Original unbranded hardware design. Single cohesive physical still life, front left three-quarter view, arranged on a seamless pale periwinkle-blue studio floor and matching backdrop, tactile soft shadows, upper left key light, truly convincing materials, subtle fine-grained print texture. Monitor occupies central-right and keyboard in foreground, comfortably include the entire computer, keyboard and mouse with room on every side. Crisp high-end Japanese industrial design magazine photography. No people, no brand logos, no border, no typography except tiny screen cursor, no watermarks, no artificial HUD overlay, no other objects. The page copy is outside the picture. The monitor should have a light stone gray front bezel and deep blue translucent side and shell, with electric ultramarine accents.

**프로젝트 카드 생성 프롬프트**

A precise 3-column by 2-row contact sheet of six different concept still life photographs for a developer's portfolio, uniform rectangular panels locked to exact thirds x halves, each panel touching its neighbors edge to edge, NO gutters, NO text, no letters, no logos anywhere. Canvas 3:2 landscape. Each cell is square and all of its objects are fully contained inside the cell with generous negative space at top and bottom so a centered widescreen crop will show the objects clearly. All six are premium sculptural product photography, slight film grain, hard clean soft-edged shadows, seamless monochrome pastel backgrounds, interesting editorial art direction, front three-quarter view. TOP LEFT: one beautiful forest-green bomber jacket on a wooden hanger floating slightly above a muted sage mint backdrop with soft shadow, authentic rich nylon fabric, centered. TOP MIDDLE: two tangible, thick plum-colored and ivory printed employee handbook binders stacked and partly fanned horizontally on a dusty lavender backdrop, no printed words, index tabs and fine page edges visible, editorial stationery shot. TOP RIGHT: three glossy cobalt large computer keyboard keycaps arranged in a diagonal over sky blue background with small white right-arrow glyph only on one key. BOTTOM LEFT: a pair of thick sculptural lacquered coral and ivory chat bubbles in dialogue on a pale peach studio background, pleasant geometric forms, clear shadows. BOTTOM MIDDLE: a single authentic closed kraft shipping box, orange packing tape and a blank white address label with a simple black barcode on side, isolated on a pale butter yellow background. BOTTOM RIGHT: a single blank cobalt diskette on powder blue matching the series. All images should feel tangible, elegant, not plastic vector illustrations or interfaces. Precise rectangular grid, equal size cells with no borders.

</details>
