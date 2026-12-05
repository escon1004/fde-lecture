# SVG 디자인 컴포넌트

6장 화면 디자인 예시에서 쓴 SVG를 **재사용 가능한 컴포넌트**로 나눈 모음

- `components/` : 컴포넌트별 SVG 파일
- `png/` : PNG 변환 이미지
- `build.py` : 기본 컴포넌트 함수 · SVG / PNG / README 생성 (`python build.py`)
- `pm_design.py` : 실습 06 추가 컴포넌트 + 프로젝트 관리 시스템 화면 조합
- `pages/` : 조합한 화면 SVG

## 사용 방법

- 컴포넌트 = **좌표(x, y)와 옵션을 받아 SVG 요소 목록을 돌려주는 함수**
- 화면 = 컴포넌트 함수를 좌표만 바꿔 여러 번 호출해서 조합
- 회색 둥근 막대 = 실제 텍스트가 들어갈 자리 (스켈레톤)
- 그림자 · 그라데이션은 `<defs>` 안에 한 번만 정의하고 `url(#id)`로 참조

## 디자인 토큰

| 이름 | 값 | 용도 |
|---|---|---|
| `bg` | `#F4F6FA` | 화면 배경 |
| `surface` | `#FFFFFF` | 카드 · 패널 배경 |
| `primary` | `#2F6FEB` | 주요 색 · 버튼 · 활성 메뉴 |
| `text` | `#1B2A4A` | 본문 글자 |
| `muted` | `#8A97AB` | 보조 글자 · 플레이스홀더 |
| `skeleton` | `#DCE3EE` | 텍스트 자리 막대 |
| `skeleton_light` | `#EEF2F7` | 보조 텍스트 자리 |
| `field` | `#F1F4F9` | 입력 상자 배경 |
| `border` | `#E3E8F0` | 구분선 |
| `green` | `#12B886` | 완료 · 정상 |
| `orange` | `#F59F00` | 대기 · 주의 |
| `red` | `#F03E3E` | 알림 · 위험 |
| `purple` | `#7C5CFF` | 에이전트 · 보조 강조 |

### 공통 `<defs>`

```svg
<defs>
  <filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="6" flood-color="#1B2A4A" flood-opacity=".08"/></filter>
  <linearGradient id="primary" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4C8DFF"/><stop offset="1" stop-color="#2F6FEB"/></linearGradient>
  <linearGradient id="agent" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7C5CFF"/><stop offset="1" stop-color="#2F6FEB"/></linearGradient>
  <linearGradient id="loginbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E8F1FF"/><stop offset="1" stop-color="#F3EEFF"/></linearGradient>
</defs>
```

## 컴포넌트 목록

1. [버튼 (Button)](#button)
2. [입력 필드 (Input)](#input)
3. [토글 스위치 (Toggle)](#toggle)
4. [체크박스 (Checkbox)](#checkbox)
5. [상태 배지 (Badge)](#badge)
6. [요약 타일 (Stat Tile)](#stat-tile)
7. [막대 차트 (Bar Chart)](#bar-chart)
8. [리스트 항목 (List Item)](#list-item)
9. [테이블 행 (Table Row)](#table-row)
10. [채팅 말풍선 (Chat Bubble)](#chat-bubble)
11. [메시지 입력창 (Message Input)](#message-input)
12. [상단 헤더 (Header)](#header)
13. [좌측 메뉴 (Sidebar)](#sidebar)
14. [에이전트 채팅창 (Agent Panel)](#agent-panel)
15. [로그인 카드 (Login Card)](#login-card)
16. [칸반 카드 (Kanban Card)](#kanban-card)
17. [사용량 카드 (Progress Card)](#progress-card)
18. [프로젝트 드롭다운 (Project Select)](#project-select)
19. [승인 카드 (Approval Card)](#approval-card)
20. [탭 (Tabs)](#tabs)
21. [선택 상자 (Select)](#select)
22. [슬라이더 (Slider)](#slider)
23. [프로젝트 카드 (Project Card)](#project-card)
24. [간트차트 (Gantt Chart)](#gantt-chart)
25. [칸반 열 (Kanban Column)](#kanban-column)
26. [문서 트리 (Doc Tree)](#doc-tree)
27. [마크다운 뷰어 (Md Viewer)](#md-viewer)
28. [코드 블록 (Code Block)](#code-block)
29. [글자 말풍선 (Text Bubble)](#text-bubble)
30. [조합 예시 · 대시보드 화면](#page-dashboard)

<a id="button"></a>

## 버튼 (Button)

- 주요 동작 버튼 · 보조(외곽선) 버튼
- 함수: `button(x, y, label, w=140, kind='primary' | 'outline')`
- 파일: `components/button.svg`

![버튼 (Button)](png/button.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="320" height="44" viewBox="0 0 320 44">
  <defs>
    <linearGradient id="primary" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4C8DFF"/><stop offset="1" stop-color="#2F6FEB"/></linearGradient>
  </defs>
  <rect x="0" y="0" width="140" height="44" rx="12" fill="url(#primary)"/>
  <text x="70" y="28" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="15" font-weight="700" fill="#FFFFFF" text-anchor="middle">저장</text>
  <rect x="170" y="0" width="140" height="44" rx="12" fill="none" stroke="#2F6FEB" stroke-width="2"/>
  <text x="240" y="28" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="15" font-weight="700" fill="#2F6FEB" text-anchor="middle">취소</text>
</svg>
```

</details>

<a id="input"></a>

## 입력 필드 (Input)

- 라벨 + 입력 상자 · 비밀번호는 점(●)으로 표시
- 함수: `input_field(x, y, label, w=320, value_dots=0)`
- 파일: `components/input.svg`

![입력 필드 (Input)](png/input.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="320" height="150" viewBox="0 0 320 150">
  <text x="0" y="14" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#8A97AB" text-anchor="start">이메일</text>
  <rect x="0" y="24" width="320" height="42" rx="10" fill="#F1F4F9"/>
  <text x="0" y="96" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#8A97AB" text-anchor="start">비밀번호</text>
  <rect x="0" y="106" width="320" height="42" rx="10" fill="#F1F4F9"/>
  <circle cx="20" cy="127" r="4" fill="#8A97AB"/>
  <circle cx="36" cy="127" r="4" fill="#8A97AB"/>
  <circle cx="52" cy="127" r="4" fill="#8A97AB"/>
  <circle cx="68" cy="127" r="4" fill="#8A97AB"/>
  <circle cx="84" cy="127" r="4" fill="#8A97AB"/>
  <circle cx="100" cy="127" r="4" fill="#8A97AB"/>
</svg>
```

</details>

<a id="toggle"></a>

## 토글 스위치 (Toggle)

- 켜짐 / 꺼짐 두 가지 상태
- 함수: `toggle(x, y, on=True)`
- 파일: `components/toggle.svg`

![토글 스위치 (Toggle)](png/toggle.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="100" height="24" viewBox="0 0 100 24">
  <rect x="0" y="0" width="42" height="24" rx="12" fill="#2F6FEB"/>
  <circle cx="30" cy="12" r="9" fill="#FFFFFF"/>
  <rect x="58" y="0" width="42" height="24" rx="12" fill="#C9D3E1"/>
  <circle cx="70" cy="12" r="9" fill="#FFFFFF"/>
</svg>
```

</details>

<a id="checkbox"></a>

## 체크박스 (Checkbox)

- 선택 / 미선택
- 함수: `checkbox(x, y, checked=True)`
- 파일: `components/checkbox.svg`

![체크박스 (Checkbox)](png/checkbox.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="60" height="22" viewBox="0 0 60 22">
  <rect x="0" y="0" width="22" height="22" rx="6" fill="#2F6FEB"/>
  <path d="M5 11 l4 4 8 -8" stroke="#FFFFFF" stroke-width="2.5" fill="none" stroke-linecap="round"/>
  <rect x="38" y="0" width="22" height="22" rx="6" fill="none" stroke="#C9D3E1" stroke-width="2"/>
</svg>
```

</details>

<a id="badge"></a>

## 상태 배지 (Badge)

- 상태 색상 = 연한 배경 + 진한 글자 · 글자 수에 맞춰 폭 자동 계산
- 함수: `badge(x, y, label, color)` → (요소 목록, 폭)
- 파일: `components/badge.svg`

![상태 배지 (Badge)](png/badge.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="200" height="24" viewBox="0 0 200 24">
  <rect x="0" y="0" width="48" height="24" rx="12" fill="#2F6FEB" opacity=".15"/>
  <text x="24" y="17" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#2F6FEB" text-anchor="middle">진행</text>
  <rect x="58" y="0" width="48" height="24" rx="12" fill="#12B886" opacity=".15"/>
  <text x="82" y="17" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#12B886" text-anchor="middle">완료</text>
  <rect x="116" y="0" width="48" height="24" rx="12" fill="#F59F00" opacity=".15"/>
  <text x="140" y="17" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#F59F00" text-anchor="middle">대기</text>
</svg>
```

</details>

<a id="stat-tile"></a>

## 요약 타일 (Stat Tile)

- 대시보드 상단 숫자 요약 · 아이콘 색으로 구분
- 함수: `stat_tile(x, y, color, w=260, h=120)`
- 파일: `components/stat-tile.svg`

![요약 타일 (Stat Tile)](png/stat-tile.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="860" height="140" viewBox="0 0 860 140">
  <defs>
    <filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="6" flood-color="#1B2A4A" flood-opacity=".08"/></filter>
  </defs>
  <rect x="10" y="6" width="260" height="120" rx="16" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="28" y="22" width="34" height="34" rx="10" fill="#2F6FEB" opacity=".15"/>
  <circle cx="45" cy="39" r="7" fill="#2F6FEB"/>
  <rect x="28" y="86" width="130" height="11" rx="5.5" fill="#DCE3EE"/>
  <rect x="28" y="104" width="78" height="8" rx="4" fill="#EEF2F7"/>
  <rect x="290" y="6" width="260" height="120" rx="16" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="308" y="22" width="34" height="34" rx="10" fill="#12B886" opacity=".15"/>
  <circle cx="325" cy="39" r="7" fill="#12B886"/>
  <rect x="308" y="86" width="130" height="11" rx="5.5" fill="#DCE3EE"/>
  <rect x="308" y="104" width="78" height="8" rx="4" fill="#EEF2F7"/>
  <rect x="570" y="6" width="260" height="120" rx="16" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="588" y="22" width="34" height="34" rx="10" fill="#F59F00" opacity=".15"/>
  <circle cx="605" cy="39" r="7" fill="#F59F00"/>
  <rect x="588" y="86" width="130" height="11" rx="5.5" fill="#DCE3EE"/>
  <rect x="588" y="104" width="78" height="8" rx="4" fill="#EEF2F7"/>
</svg>
```

</details>

<a id="bar-chart"></a>

## 막대 차트 (Bar Chart)

- 값 목록 → 막대 높이 자동 계산 · 오른쪽으로 갈수록 진하게
- 함수: `bar_chart(x, y, values, w=380, h=280)`
- 파일: `components/bar-chart.svg`

![막대 차트 (Bar Chart)](png/bar-chart.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="400" height="300" viewBox="0 0 400 300">
  <defs>
    <filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="6" flood-color="#1B2A4A" flood-opacity=".08"/></filter>
  </defs>
  <rect x="10" y="6" width="380" height="280" rx="16" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="30" y="26" width="120" height="12" rx="6" fill="#DCE3EE"/>
  <rect x="30" y="154.308" width="28" height="107.692" rx="6" fill="#2F6FEB" opacity="0.35"/>
  <rect x="92.4" y="115.846" width="28" height="146.154" rx="6" fill="#2F6FEB" opacity="0.48"/>
  <rect x="154.8" y="177.385" width="28" height="84.6154" rx="6" fill="#2F6FEB" opacity="0.61"/>
  <rect x="217.2" y="85.0769" width="28" height="176.923" rx="6" fill="#2F6FEB" opacity="0.74"/>
  <rect x="279.6" y="131.231" width="28" height="130.769" rx="6" fill="#2F6FEB" opacity="0.87"/>
  <rect x="342" y="62" width="28" height="200" rx="6" fill="#2F6FEB" opacity="1.00"/>
</svg>
```

</details>

<a id="list-item"></a>

## 리스트 항목 (List Item)

- 아이콘 원 + 제목·부제 자리(스켈레톤)
- 함수: `list_item(x, y, color, w=300)`
- 파일: `components/list-item.svg`

![리스트 항목 (List Item)](png/list-item.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="300" height="150" viewBox="0 0 300 150">
  <circle cx="12" cy="12" r="12" fill="#2F6FEB" opacity=".2"/>
  <rect x="34" y="2" width="150" height="10" rx="5" fill="#DCE3EE"/>
  <rect x="34" y="18" width="90" height="8" rx="4" fill="#EEF2F7"/>
  <circle cx="12" cy="62" r="12" fill="#12B886" opacity=".2"/>
  <rect x="34" y="52" width="150" height="10" rx="5" fill="#DCE3EE"/>
  <rect x="34" y="68" width="90" height="8" rx="4" fill="#EEF2F7"/>
  <circle cx="12" cy="112" r="12" fill="#F59F00" opacity=".2"/>
  <rect x="34" y="102" width="150" height="10" rx="5" fill="#DCE3EE"/>
  <rect x="34" y="118" width="90" height="8" rx="4" fill="#EEF2F7"/>
</svg>
```

</details>

<a id="table-row"></a>

## 테이블 행 (Table Row)

- 체크박스 + 텍스트 자리 + 상태 배지 + 구분선
- 함수: `table_row(x, y, status, color, w=520)`
- 파일: `components/table-row.svg`

![테이블 행 (Table Row)](png/table-row.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="520" height="140" viewBox="0 0 520 140">
  <rect x="0" y="4" width="22" height="22" rx="6" fill="none" stroke="#C9D3E1" stroke-width="2"/>
  <rect x="36" y="10" width="90" height="9" rx="4.5" fill="#DCE3EE"/>
  <rect x="150" y="10" width="80" height="9" rx="4.5" fill="#EEF2F7"/>
  <rect x="270" y="3" width="48" height="24" rx="12" fill="#2F6FEB" opacity=".15"/>
  <text x="294" y="20" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#2F6FEB" text-anchor="middle">진행</text>
  <rect x="400" y="10" width="70" height="9" rx="4.5" fill="#EEF2F7"/>
  <rect x="0" y="38" width="520" height="1" rx="0" fill="#EEF2F7"/>
  <rect x="0" y="50" width="22" height="22" rx="6" fill="none" stroke="#C9D3E1" stroke-width="2"/>
  <rect x="36" y="56" width="90" height="9" rx="4.5" fill="#DCE3EE"/>
  <rect x="150" y="56" width="80" height="9" rx="4.5" fill="#EEF2F7"/>
  <rect x="270" y="49" width="48" height="24" rx="12" fill="#12B886" opacity=".15"/>
  <text x="294" y="66" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#12B886" text-anchor="middle">완료</text>
  <rect x="400" y="56" width="70" height="9" rx="4.5" fill="#EEF2F7"/>
  <rect x="0" y="84" width="520" height="1" rx="0" fill="#EEF2F7"/>
  <rect x="0" y="96" width="22" height="22" rx="6" fill="none" stroke="#C9D3E1" stroke-width="2"/>
  <rect x="36" y="102" width="90" height="9" rx="4.5" fill="#DCE3EE"/>
  <rect x="150" y="102" width="80" height="9" rx="4.5" fill="#EEF2F7"/>
  <rect x="270" y="95" width="48" height="24" rx="12" fill="#F59F00" opacity=".15"/>
  <text x="294" y="112" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#F59F00" text-anchor="middle">대기</text>
  <rect x="400" y="102" width="70" height="9" rx="4.5" fill="#EEF2F7"/>
  <rect x="0" y="130" width="520" height="1" rx="0" fill="#EEF2F7"/>
</svg>
```

</details>

<a id="chat-bubble"></a>

## 채팅 말풍선 (Chat Bubble)

- 에이전트 = 흰색 왼쪽 · 사용자 = 파란 그라데이션 오른쪽
- 함수: `chat_bubble(x, y, who='agent' | 'user', lines=2, w=280)`
- 파일: `components/chat-bubble.svg`

![채팅 말풍선 (Chat Bubble)](png/chat-bubble.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="360" height="200" viewBox="0 0 360 200">
  <defs>
    <linearGradient id="primary" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4C8DFF"/><stop offset="1" stop-color="#2F6FEB"/></linearGradient>
  </defs>
  <rect x="0" y="0" width="280" height="62" rx="16" fill="#FFFFFF" stroke="#E3E8F0" stroke-width="1.5"/>
  <rect x="18" y="16" width="230" height="9" rx="4.5" fill="#C9D3E1"/>
  <rect x="18" y="34" width="172.5" height="9" rx="4.5" fill="#C9D3E1"/>
  <rect x="80" y="76" width="280" height="44" rx="16" fill="url(#primary)"/>
  <rect x="98" y="92" width="230" height="9" rx="4.5" fill="#FFFFFF" opacity=".75"/>
  <rect x="0" y="134" width="300" height="62" rx="16" fill="#FFFFFF" stroke="#E3E8F0" stroke-width="1.5"/>
  <rect x="18" y="150" width="250" height="9" rx="4.5" fill="#C9D3E1"/>
  <rect x="18" y="168" width="187.5" height="9" rx="4.5" fill="#C9D3E1"/>
</svg>
```

</details>

<a id="message-input"></a>

## 메시지 입력창 (Message Input)

- 둥근 입력창 + 전송 버튼
- 함수: `message_input(x, y, w=360)`
- 파일: `components/message-input.svg`

![메시지 입력창 (Message Input)](png/message-input.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="360" height="48" viewBox="0 0 360 48">
  <defs>
    <linearGradient id="primary" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4C8DFF"/><stop offset="1" stop-color="#2F6FEB"/></linearGradient>
  </defs>
  <rect x="0" y="0" width="360" height="48" rx="24" fill="#F1F4F9"/>
  <text x="22" y="30" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="500" fill="#8A97AB" text-anchor="start">메시지 입력</text>
  <circle cx="334" cy="24" r="18" fill="url(#primary)"/>
  <path d="M326 24 H342 M336 17 L343 24 L336 31" stroke="#FFFFFF" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

</details>

<a id="header"></a>

## 상단 헤더 (Header)

- 로고 · 서비스 이름 · 검색 · 프로필
- 함수: `header(w=1000, title='업무 포털')`
- 파일: `components/header.svg`

![상단 헤더 (Header)](png/header.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="57" viewBox="0 0 1000 57">
  <defs>
    <linearGradient id="primary" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4C8DFF"/><stop offset="1" stop-color="#2F6FEB"/></linearGradient>
  </defs>
  <rect x="0" y="0" width="1000" height="56" rx="0" fill="#FFFFFF"/>
  <rect x="0" y="56" width="1000" height="1" rx="0" fill="#E3E8F0"/>
  <rect x="18" y="13" width="30" height="30" rx="9" fill="url(#primary)"/>
  <path d="M26.1 34 L33 22 L39.9 34 Z" fill="#FFFFFF"/>
  <text x="58" y="35" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="17" font-weight="900" fill="#1B2A4A" text-anchor="start">업무 포털</text>
  <rect x="360" y="14" width="300" height="28" rx="14" fill="#F1F4F9"/>
  <text x="382" y="33" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="500" fill="#8A97AB" text-anchor="start">검색</text>
  <circle cx="960" cy="28" r="14" fill="#C9D8F5"/>
</svg>
```

</details>

<a id="sidebar"></a>

## 좌측 메뉴 (Sidebar)

- 메뉴 목록 · 현재 메뉴 강조 · 그룹 이름(선택)
- 함수: `sidebar(items, active, h=563, group=None)`
- 파일: `components/sidebar.svg`

![좌측 메뉴 (Sidebar)](png/sidebar.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="181" height="260" viewBox="0 0 181 260">
  <rect x="0" y="0" width="180" height="260" rx="0" fill="#FFFFFF"/>
  <rect x="180" y="0" width="1" height="260" rx="0" fill="#E3E8F0"/>
  <rect x="10" y="15" width="160" height="38" rx="10" fill="#E8F1FF"/>
  <rect x="10" y="15" width="4" height="38" rx="2" fill="#2F6FEB"/>
  <rect x="26" y="27" width="16" height="16" rx="5" fill="none" stroke="#2F6FEB" stroke-width="2"/>
  <text x="52" y="41" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="15" font-weight="700" fill="#2F6FEB" text-anchor="start">대시보드</text>
  <rect x="26" y="71" width="16" height="16" rx="5" fill="none" stroke="#5B6B82" stroke-width="2"/>
  <text x="52" y="85" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="15" font-weight="500" fill="#5B6B82" text-anchor="start">페이지1</text>
  <rect x="26" y="115" width="16" height="16" rx="5" fill="none" stroke="#5B6B82" stroke-width="2"/>
  <text x="52" y="129" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="15" font-weight="500" fill="#5B6B82" text-anchor="start">페이지2</text>
  <rect x="26" y="159" width="16" height="16" rx="5" fill="none" stroke="#5B6B82" stroke-width="2"/>
  <text x="52" y="173" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="15" font-weight="500" fill="#5B6B82" text-anchor="start">페이지3</text>
  <rect x="26" y="203" width="16" height="16" rx="5" fill="none" stroke="#5B6B82" stroke-width="2"/>
  <text x="52" y="217" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="15" font-weight="500" fill="#5B6B82" text-anchor="start">사용자 설정</text>
</svg>
```

</details>

<a id="agent-panel"></a>

## 에이전트 채팅창 (Agent Panel)

- 말풍선 + 메시지 입력창 조합 · 화면 우측 고정
- 함수: `agent_panel(x=0, y=0, w=240, h=564)`
- 파일: `components/agent-panel.svg`

![에이전트 채팅창 (Agent Panel)](png/agent-panel.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="240" height="420" viewBox="0 0 240 420">
  <defs>
    <linearGradient id="primary" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4C8DFF"/><stop offset="1" stop-color="#2F6FEB"/></linearGradient>
    <linearGradient id="agent" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7C5CFF"/><stop offset="1" stop-color="#2F6FEB"/></linearGradient>
  </defs>
  <rect x="0" y="0" width="240" height="420" rx="0" fill="#FFFFFF"/>
  <rect x="0" y="0" width="1" height="420" rx="0" fill="#E3E8F0"/>
  <circle cx="28" cy="32" r="14" fill="url(#agent)"/>
  <path d="M28 22.9 l2.548 6.552 6.552 2.548 -6.552 2.548 -2.548 6.552 -2.548 -6.552 -6.552 -2.548 6.552 -2.548 z" fill="#FFFFFF"/>
  <text x="50" y="38" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="16" font-weight="900" fill="#1B2A4A" text-anchor="start">에이전트</text>
  <rect x="16" y="68" width="180" height="62" rx="16" fill="#FFFFFF" stroke="#E3E8F0" stroke-width="1.5"/>
  <rect x="34" y="84" width="130" height="9" rx="4.5" fill="#C9D3E1"/>
  <rect x="34" y="102" width="97.5" height="9" rx="4.5" fill="#C9D3E1"/>
  <rect x="60" y="144" width="164" height="44" rx="16" fill="url(#primary)"/>
  <rect x="78" y="160" width="114" height="9" rx="4.5" fill="#FFFFFF" opacity=".75"/>
  <rect x="16" y="202" width="190" height="80" rx="16" fill="#FFFFFF" stroke="#E3E8F0" stroke-width="1.5"/>
  <rect x="34" y="218" width="140" height="9" rx="4.5" fill="#C9D3E1"/>
  <rect x="34" y="236" width="105" height="9" rx="4.5" fill="#C9D3E1"/>
  <rect x="34" y="254" width="70" height="9" rx="4.5" fill="#C9D3E1"/>
  <rect x="12" y="360" width="216" height="48" rx="24" fill="#F1F4F9"/>
  <text x="34" y="390" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="500" fill="#8A97AB" text-anchor="start">메시지 입력</text>
  <circle cx="202" cy="384" r="18" fill="url(#primary)"/>
  <path d="M194 384 H210 M204 377 L211 384 L204 391" stroke="#FFFFFF" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

</details>

<a id="login-card"></a>

## 로그인 카드 (Login Card)

- 로고 + 입력 필드 2개 + 버튼 조합
- 함수: `login_card(x, y)`
- 파일: `components/login-card.svg`

![로그인 카드 (Login Card)](png/login-card.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="380" height="480" viewBox="0 0 380 480">
  <defs>
    <linearGradient id="primary" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4C8DFF"/><stop offset="1" stop-color="#2F6FEB"/></linearGradient>
    <filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="6" flood-color="#1B2A4A" flood-opacity=".08"/></filter>
  </defs>
  <rect width="380" height="480" fill="#F4F6FA"/>
  <rect x="20" y="16" width="340" height="440" rx="20" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="166" y="50" width="48" height="48" rx="14.4" fill="url(#primary)"/>
  <path d="M178.96 83.6 L190 64.4 L201.04 83.6 Z" fill="#FFFFFF"/>
  <text x="190" y="132" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="26" font-weight="900" fill="#1B2A4A" text-anchor="middle">로그인</text>
  <text x="60" y="174" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#8A97AB" text-anchor="start">아이디</text>
  <rect x="60" y="184" width="260" height="42" rx="10" fill="#F1F4F9"/>
  <text x="60" y="252" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#8A97AB" text-anchor="start">비밀번호</text>
  <rect x="60" y="262" width="260" height="42" rx="10" fill="#F1F4F9"/>
  <circle cx="80" cy="283" r="4" fill="#8A97AB"/>
  <circle cx="96" cy="283" r="4" fill="#8A97AB"/>
  <circle cx="112" cy="283" r="4" fill="#8A97AB"/>
  <circle cx="128" cy="283" r="4" fill="#8A97AB"/>
  <circle cx="144" cy="283" r="4" fill="#8A97AB"/>
  <circle cx="160" cy="283" r="4" fill="#8A97AB"/>
  <rect x="60" y="328" width="260" height="44" rx="12" fill="url(#primary)"/>
  <text x="190" y="356" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="15" font-weight="700" fill="#FFFFFF" text-anchor="middle">로그인</text>
  <rect x="120" y="408" width="140" height="8" rx="4" fill="#DCE3EE"/>
</svg>
```

</details>

<a id="kanban-card"></a>

## 칸반 카드 (Kanban Card)

- 보드 화면의 작업 카드 · 색 태그 + 담당자 원
- 함수: `kanban_card(x, y, color)`
- 파일: `components/kanban-card.svg`

![칸반 카드 (Kanban Card)](png/kanban-card.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="520" height="120" viewBox="0 0 520 120">
  <defs>
    <filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="6" flood-color="#1B2A4A" flood-opacity=".08"/></filter>
  </defs>
  <rect width="520" height="120" fill="#F4F6FA"/>
  <rect x="10" y="8" width="150" height="96" rx="12" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="24" y="26" width="110" height="9" rx="4.5" fill="#C9D3E1"/>
  <rect x="24" y="44" width="80" height="7" rx="3.5" fill="#EEF2F7"/>
  <rect x="24" y="68" width="40" height="18" rx="9" fill="#F59F00" opacity=".18"/>
  <circle cx="140" cy="78" r="10" fill="#C9D8F5"/>
  <rect x="180" y="8" width="150" height="96" rx="12" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="194" y="26" width="110" height="9" rx="4.5" fill="#C9D3E1"/>
  <rect x="194" y="44" width="80" height="7" rx="3.5" fill="#EEF2F7"/>
  <rect x="194" y="68" width="40" height="18" rx="9" fill="#2F6FEB" opacity=".18"/>
  <circle cx="310" cy="78" r="10" fill="#C9D8F5"/>
  <rect x="350" y="8" width="150" height="96" rx="12" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="364" y="26" width="110" height="9" rx="4.5" fill="#C9D3E1"/>
  <rect x="364" y="44" width="80" height="7" rx="3.5" fill="#EEF2F7"/>
  <rect x="364" y="68" width="40" height="18" rx="9" fill="#12B886" opacity=".18"/>
  <circle cx="480" cy="78" r="10" fill="#C9D8F5"/>
</svg>
```

</details>

<a id="progress-card"></a>

## 사용량 카드 (Progress Card)

- 라벨 + 퍼센트 + 진행 막대
- 함수: `progress_card(x, y, label, value, color, w=240)`
- 파일: `components/progress-card.svg`

![사용량 카드 (Progress Card)](png/progress-card.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="780" height="150" viewBox="0 0 780 150">
  <defs>
    <filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="6" flood-color="#1B2A4A" flood-opacity=".08"/></filter>
  </defs>
  <rect width="780" height="150" fill="#F4F6FA"/>
  <rect x="10" y="8" width="240" height="130" rx="12" fill="#FFFFFF" filter="url(#shadow)"/>
  <text x="30" y="40" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="15" font-weight="700" fill="#1B2A4A" text-anchor="start">CPU</text>
  <text x="230" y="72" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="20" font-weight="900" fill="#2F6FEB" text-anchor="end">42%</text>
  <rect x="30" y="90" width="200" height="14" rx="7" fill="#EEF2F7"/>
  <rect x="30" y="90" width="84" height="14" rx="7" fill="#2F6FEB"/>
  <rect x="30" y="118" width="100" height="7" rx="3.5" fill="#EEF2F7"/>
  <rect x="266" y="8" width="240" height="130" rx="12" fill="#FFFFFF" filter="url(#shadow)"/>
  <text x="286" y="40" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="15" font-weight="700" fill="#1B2A4A" text-anchor="start">메모리</text>
  <text x="486" y="72" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="20" font-weight="900" fill="#7C5CFF" text-anchor="end">68%</text>
  <rect x="286" y="90" width="200" height="14" rx="7" fill="#EEF2F7"/>
  <rect x="286" y="90" width="136" height="14" rx="7" fill="#7C5CFF"/>
  <rect x="286" y="118" width="100" height="7" rx="3.5" fill="#EEF2F7"/>
  <rect x="522" y="8" width="240" height="130" rx="12" fill="#FFFFFF" filter="url(#shadow)"/>
  <text x="542" y="40" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="15" font-weight="700" fill="#1B2A4A" text-anchor="start">저장공간</text>
  <text x="742" y="72" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="20" font-weight="900" fill="#F59F00" text-anchor="end">81%</text>
  <rect x="542" y="90" width="200" height="14" rx="7" fill="#EEF2F7"/>
  <rect x="542" y="90" width="162" height="14" rx="7" fill="#F59F00"/>
  <rect x="542" y="118" width="100" height="7" rx="3.5" fill="#EEF2F7"/>
</svg>
```

</details>

<a id="project-select"></a>

## 프로젝트 드롭다운 (Project Select)

- 좌측 메뉴 상단 · 현재 프로젝트 표시 · 펼치면 프로젝트 목록 + 새 프로젝트
- 함수: `project_select(x, y, name, color, w=160, open_=False, items=())`
- 파일: `components/project-select.svg`

![프로젝트 드롭다운 (Project Select)](png/project-select.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="420" height="270" viewBox="0 0 420 270">
  <defs>
    <filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="6" flood-color="#1B2A4A" flood-opacity=".08"/></filter>
  </defs>
  <rect x="6" y="6" width="160" height="40" rx="10" fill="#F1F4F9"/>
  <rect x="18" y="19" width="14" height="14" rx="4" fill="#2F6FEB"/>
  <text x="40" y="32" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="900" fill="#1B2A4A" text-anchor="start">프로젝트 A</text>
  <path d="M142 23 l6 6 6 -6" stroke="#8A97AB" stroke-width="2" fill="none" stroke-linecap="round"/>
  <rect x="216" y="6" width="160" height="40" rx="10" fill="#F1F4F9"/>
  <rect x="228" y="19" width="14" height="14" rx="4" fill="#2F6FEB"/>
  <text x="250" y="32" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="900" fill="#1B2A4A" text-anchor="start">프로젝트 A</text>
  <path d="M352 23 l6 6 6 -6" stroke="#8A97AB" stroke-width="2" fill="none" stroke-linecap="round"/>
  <rect x="216" y="52" width="200" height="200" rx="12" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="216" y="52" width="200" height="200" rx="12" fill="none" stroke="#E3E8F0"/>
  <rect x="222" y="60" width="188" height="32" rx="8" fill="#E8F1FF"/>
  <rect x="232" y="69" width="14" height="14" rx="4" fill="#2F6FEB"/>
  <text x="256" y="81" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="700" fill="#2F6FEB" text-anchor="start">프로젝트 A</text>
  <path d="M388 76 l4 4 8 -8" stroke="#2F6FEB" stroke-width="2.5" fill="none" stroke-linecap="round"/>
  <rect x="232" y="105" width="14" height="14" rx="4" fill="#F59F00"/>
  <text x="256" y="117" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="500" fill="#1B2A4A" text-anchor="start">프로젝트 B</text>
  <rect x="232" y="141" width="14" height="14" rx="4" fill="#12B886"/>
  <text x="256" y="153" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="500" fill="#1B2A4A" text-anchor="start">프로젝트 C</text>
  <rect x="232" y="177" width="14" height="14" rx="4" fill="#7C5CFF"/>
  <text x="256" y="189" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="500" fill="#1B2A4A" text-anchor="start">프로젝트 D</text>
  <rect x="228" y="208" width="176" height="1" rx="0" fill="#E3E8F0"/>
  <text x="232" y="234" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="700" fill="#2F6FEB" text-anchor="start">+ 새 프로젝트</text>
</svg>
```

</details>

<a id="approval-card"></a>

## 승인 카드 (Approval Card)

- Agent가 만든 Task를 사람이 승인 / 취소 · 상태별 표시(대기 · 승인 · 취소)
- 함수: `approval_card(x, y, w=420, state='pending' | 'approved' | 'canceled')`
- 파일: `components/approval-card.svg`

![승인 카드 (Approval Card)](png/approval-card.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="210" viewBox="0 0 900 210">
  <defs>
    <linearGradient id="primary" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4C8DFF"/><stop offset="1" stop-color="#2F6FEB"/></linearGradient>
    <filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="6" flood-color="#1B2A4A" flood-opacity=".08"/></filter>
  </defs>
  <rect width="900" height="210" fill="#F4F6FA"/>
  <rect x="6" y="6" width="440" height="196" rx="14" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="6" y="6" width="6" height="196" rx="3" fill="#7C5CFF"/>
  <rect x="30" y="24" width="92" height="22" rx="11" fill="#7C5CFF" opacity=".15"/>
  <text x="76" y="40" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="700" fill="#7C5CFF" text-anchor="middle">Task 등록 요청</text>
  <text x="30" y="76" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="18" font-weight="900" fill="#1B2A4A" text-anchor="start">로그인 API 개발</text>
  <text x="30" y="106" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#8A97AB" text-anchor="start">프로젝트</text>
  <text x="106" y="106" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#1B2A4A" text-anchor="start">프로젝트 A</text>
  <text x="30" y="130" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#8A97AB" text-anchor="start">상태</text>
  <text x="106" y="130" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#1B2A4A" text-anchor="start">대기</text>
  <text x="30" y="154" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#8A97AB" text-anchor="start">마감</text>
  <text x="106" y="154" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#1B2A4A" text-anchor="start">금요일</text>
  <rect x="210" y="142" width="100" height="44" rx="12" fill="none" stroke="#2F6FEB" stroke-width="2"/>
  <text x="260" y="170" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="15" font-weight="700" fill="#2F6FEB" text-anchor="middle">취소</text>
  <rect x="322" y="142" width="100" height="44" rx="12" fill="url(#primary)"/>
  <text x="372" y="170" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="15" font-weight="700" fill="#FFFFFF" text-anchor="middle">승인</text>
  <rect x="456" y="6" width="440" height="196" rx="14" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="456" y="6" width="6" height="196" rx="3" fill="#7C5CFF"/>
  <rect x="480" y="24" width="92" height="22" rx="11" fill="#7C5CFF" opacity=".15"/>
  <text x="526" y="40" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="700" fill="#7C5CFF" text-anchor="middle">Task 등록 요청</text>
  <text x="480" y="76" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="18" font-weight="900" fill="#1B2A4A" text-anchor="start">로그인 API 개발</text>
  <text x="480" y="106" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#8A97AB" text-anchor="start">프로젝트</text>
  <text x="556" y="106" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#1B2A4A" text-anchor="start">프로젝트 A</text>
  <text x="480" y="130" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#8A97AB" text-anchor="start">상태</text>
  <text x="556" y="130" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#1B2A4A" text-anchor="start">대기</text>
  <text x="480" y="154" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#8A97AB" text-anchor="start">마감</text>
  <text x="556" y="154" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#1B2A4A" text-anchor="start">금요일</text>
  <rect x="746" y="148" width="126" height="32" rx="16" fill="#12B886" opacity=".15"/>
  <path d="M762 164 l4 4 8 -8" stroke="#12B886" stroke-width="2.5" fill="none" stroke-linecap="round"/>
  <text x="784" y="169" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#12B886" text-anchor="start">승인 · 등록됨</text>
</svg>
```

</details>

<a id="tabs"></a>

## 탭 (Tabs)

- 페이지 안 보기 전환 · 현재 탭 강조
- 함수: `tabs(x, y, items, active)`
- 파일: `components/tabs.svg`

![탭 (Tabs)](png/tabs.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="380" height="38" viewBox="0 0 380 38">
  <defs>
    <filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="6" flood-color="#1B2A4A" flood-opacity=".08"/></filter>
  </defs>
  <rect x="0" y="0" width="316" height="38" rx="12" fill="#E9EDF3"/>
  <text x="35" y="24" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="500" fill="#8A97AB" text-anchor="middle">개요</text>
  <rect x="66" y="4" width="92" height="30" rx="9" fill="#FFFFFF" filter="url(#shadow)"/>
  <text x="112" y="24" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="700" fill="#1B2A4A" text-anchor="middle">간트차트</text>
  <text x="204" y="24" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="500" fill="#8A97AB" text-anchor="middle">칸반보드</text>
  <text x="281" y="24" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="500" fill="#8A97AB" text-anchor="middle">문서</text>
</svg>
```

</details>

<a id="select"></a>

## 선택 상자 (Select)

- 라벨 + 값 + ▾
- 함수: `select(x, y, label, value, w=280, value_mono=False)`
- 파일: `components/select.svg`

![선택 상자 (Select)](png/select.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="300" height="66" viewBox="0 0 300 66">
  <text x="0" y="14" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#8A97AB" text-anchor="start">Provider</text>
  <rect x="0" y="24" width="280" height="42" rx="10" fill="#F1F4F9"/>
  <text x="16" y="50" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="500" fill="#1B2A4A" text-anchor="start">OpenRouter</text>
  <path d="M254 41 l6 6 6 -6" stroke="#8A97AB" stroke-width="2" fill="none" stroke-linecap="round"/>
</svg>
```

</details>

<a id="slider"></a>

## 슬라이더 (Slider)

- 라벨 + 값 + 막대
- 함수: `slider(x, y, label, value, w=280, shown='0.3')`
- 파일: `components/slider.svg`

![슬라이더 (Slider)](png/slider.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="300" height="50" viewBox="0 0 300 50">
  <text x="0" y="14" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#8A97AB" text-anchor="start">Temperature</text>
  <text x="280" y="14" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="900" fill="#1B2A4A" text-anchor="end">0.3</text>
  <rect x="0" y="34" width="280" height="6" rx="3" fill="#EEF2F7"/>
  <rect x="0" y="34" width="84" height="6" rx="3" fill="#2F6FEB"/>
  <circle cx="84.0" cy="37" r="9" fill="#FFFFFF" stroke="#2F6FEB" stroke-width="3"/>
</svg>
```

</details>

<a id="project-card"></a>

## 프로젝트 카드 (Project Card)

- 이름 · 상태 · 진행률 · 참여자
- 함수: `project_card(x, y, name, value, color, status)`
- 파일: `components/project-card.svg`

![프로젝트 카드 (Project Card)](png/project-card.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="580" height="210" viewBox="0 0 580 210">
  <defs>
    <filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="6" flood-color="#1B2A4A" flood-opacity=".08"/></filter>
  </defs>
  <rect width="580" height="210" fill="#F4F6FA"/>
  <rect x="10" y="6" width="272" height="190" rx="16" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="30" y="26" width="36" height="36" rx="10" fill="#2F6FEB" opacity=".15"/>
  <rect x="40" y="36" width="16" height="16" rx="4" fill="#2F6FEB"/>
  <text x="78" y="50" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="17" font-weight="900" fill="#1B2A4A" text-anchor="start">프로젝트 A</text>
  <rect x="212" y="26" width="48" height="24" rx="12" fill="#2F6FEB" opacity=".15"/>
  <text x="236" y="43" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#2F6FEB" text-anchor="middle">진행</text>
  <rect x="30" y="82" width="212" height="9" rx="4.5" fill="#DCE3EE"/>
  <rect x="30" y="100" width="162" height="9" rx="4.5" fill="#EEF2F7"/>
  <text x="30" y="138" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="700" fill="#8A97AB" text-anchor="start">진행률</text>
  <text x="262" y="138" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="900" fill="#2F6FEB" text-anchor="end">72%</text>
  <rect x="30" y="148" width="232" height="10" rx="5" fill="#EEF2F7"/>
  <rect x="30" y="148" width="167.04" height="10" rx="5" fill="#2F6FEB"/>
  <circle cx="42" cy="174" r="11" fill="#C9D8F5" stroke="#FFFFFF" stroke-width="2.5"/>
  <circle cx="57.4" cy="174" r="11" fill="#D3F0E6" stroke="#FFFFFF" stroke-width="2.5"/>
  <circle cx="72.8" cy="174" r="11" fill="#FCE7C8" stroke="#FFFFFF" stroke-width="2.5"/>
  <rect x="298" y="6" width="272" height="190" rx="16" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="318" y="26" width="36" height="36" rx="10" fill="#F59F00" opacity=".15"/>
  <rect x="328" y="36" width="16" height="16" rx="4" fill="#F59F00"/>
  <text x="366" y="50" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="17" font-weight="900" fill="#1B2A4A" text-anchor="start">프로젝트 B</text>
  <rect x="500" y="26" width="48" height="24" rx="12" fill="#F59F00" opacity=".15"/>
  <text x="524" y="43" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#F59F00" text-anchor="middle">대기</text>
  <rect x="318" y="82" width="212" height="9" rx="4.5" fill="#DCE3EE"/>
  <rect x="318" y="100" width="162" height="9" rx="4.5" fill="#EEF2F7"/>
  <text x="318" y="138" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="700" fill="#8A97AB" text-anchor="start">진행률</text>
  <text x="550" y="138" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="900" fill="#F59F00" text-anchor="end">45%</text>
  <rect x="318" y="148" width="232" height="10" rx="5" fill="#EEF2F7"/>
  <rect x="318" y="148" width="104.4" height="10" rx="5" fill="#F59F00"/>
  <circle cx="330" cy="174" r="11" fill="#C9D8F5" stroke="#FFFFFF" stroke-width="2.5"/>
  <circle cx="345.4" cy="174" r="11" fill="#D3F0E6" stroke="#FFFFFF" stroke-width="2.5"/>
  <circle cx="360.8" cy="174" r="11" fill="#FCE7C8" stroke="#FFFFFF" stroke-width="2.5"/>
</svg>
```

</details>

<a id="gantt-chart"></a>

## 간트차트 (Gantt Chart)

- 작업별 기간 막대 · 진행률 채움 · 오늘 표시선 · 주말 음영
- 함수: `gantt_chart(x, y, w, h, rows, days=14, today=6)` · rows = (이름, 시작일, 기간, 색, 진행률)
- 파일: `components/gantt-chart.svg`

![간트차트 (Gantt Chart)](png/gantt-chart.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="720" height="220" viewBox="0 0 720 220">
  <defs>
    <filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="6" flood-color="#1B2A4A" flood-opacity=".08"/></filter>
  </defs>
  <rect width="720" height="220" fill="#F4F6FA"/>
  <rect x="10" y="6" width="700" height="206" rx="16" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="10" y="6" width="700" height="44" rx="16" fill="#F7F9FC"/>
  <rect x="10" y="36" width="700" height="14" rx="0" fill="#F7F9FC"/>
  <text x="30" y="34" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#8A97AB" text-anchor="start">작업</text>
  <text x="178.929" y="34" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="700" fill="#8A97AB" text-anchor="middle">1</text>
  <text x="216.786" y="34" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="700" fill="#8A97AB" text-anchor="middle">2</text>
  <text x="254.643" y="34" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="700" fill="#8A97AB" text-anchor="middle">3</text>
  <text x="292.5" y="34" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="700" fill="#8A97AB" text-anchor="middle">4</text>
  <text x="330.357" y="34" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="700" fill="#8A97AB" text-anchor="middle">5</text>
  <text x="368.214" y="34" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="700" fill="#8A97AB" text-anchor="middle">6</text>
  <rect x="349.286" y="50" width="37.8571" height="162" rx="0" fill="#F7F9FC"/>
  <text x="406.071" y="34" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="700" fill="#2F6FEB" text-anchor="middle">7</text>
  <rect x="387.143" y="50" width="37.8571" height="162" rx="0" fill="#F7F9FC"/>
  <text x="443.929" y="34" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="700" fill="#8A97AB" text-anchor="middle">8</text>
  <text x="481.786" y="34" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="700" fill="#8A97AB" text-anchor="middle">9</text>
  <text x="519.643" y="34" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="700" fill="#8A97AB" text-anchor="middle">10</text>
  <text x="557.5" y="34" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="700" fill="#8A97AB" text-anchor="middle">11</text>
  <text x="595.357" y="34" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="700" fill="#8A97AB" text-anchor="middle">12</text>
  <text x="633.214" y="34" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="700" fill="#8A97AB" text-anchor="middle">13</text>
  <rect x="614.286" y="50" width="37.8571" height="162" rx="0" fill="#F7F9FC"/>
  <text x="671.071" y="34" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="700" fill="#8A97AB" text-anchor="middle">14</text>
  <rect x="652.143" y="50" width="37.8571" height="162" rx="0" fill="#F7F9FC"/>
  <text x="30" y="89.6667" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="500" fill="#1B2A4A" text-anchor="start">요구사항 정리</text>
  <rect x="163" y="74.6667" width="107.571" height="20" rx="6" fill="#12B886" opacity=".22"/>
  <rect x="163" y="74.6667" width="107.571" height="20" rx="6" fill="#12B886"/>
  <rect x="26" y="107.333" width="668" height="1" rx="0" fill="#EEF2F7"/>
  <text x="30" y="135" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="500" fill="#1B2A4A" text-anchor="start">DB 설계</text>
  <rect x="238.714" y="120" width="145.429" height="20" rx="6" fill="#2F6FEB" opacity=".22"/>
  <rect x="238.714" y="120" width="87.2571" height="20" rx="6" fill="#2F6FEB"/>
  <rect x="26" y="152.667" width="668" height="1" rx="0" fill="#EEF2F7"/>
  <text x="30" y="180.333" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="500" fill="#1B2A4A" text-anchor="start">백엔드 API</text>
  <rect x="352.286" y="165.333" width="221.143" height="20" rx="6" fill="#7C5CFF" opacity=".22"/>
  <rect x="352.286" y="165.333" width="44.2286" height="20" rx="6" fill="#7C5CFF"/>
  <path d="M406.07142857142856 50 V204" stroke="#F03E3E" stroke-width="2" stroke-dasharray="4 4"/>
  <circle cx="406.07142857142856" cy="50" r="4" fill="#F03E3E"/>
</svg>
```

</details>

<a id="kanban-column"></a>

## 칸반 열 (Kanban Column)

- 열 제목 · 개수 · 작업 카드 · Agent가 등록한 새 Task 강조
- 함수: `kanban_column(x, y, title, color, n, w=190, h=470, new_title=None)`
- 파일: `components/kanban-column.svg`

![칸반 열 (Kanban Column)](png/kanban-column.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="420" height="380" viewBox="0 0 420 380">
  <defs>
    <filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="6" flood-color="#1B2A4A" flood-opacity=".08"/></filter>
  </defs>
  <rect width="420" height="380" fill="#F4F6FA"/>
  <rect x="10" y="6" width="190" height="366" rx="14" fill="#EBEFF5"/>
  <circle cx="28" cy="30" r="5" fill="#F59F00"/>
  <text x="40" y="35" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="900" fill="#1B2A4A" text-anchor="start">대기</text>
  <rect x="160" y="20" width="26" height="20" rx="10" fill="#FFFFFF"/>
  <text x="173" y="35" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="700" fill="#8A97AB" text-anchor="middle">3</text>
  <rect x="20" y="54" width="170" height="96" rx="12" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="20" y="54" width="170" height="96" rx="12" fill="none" stroke="#7C5CFF" stroke-width="2"/>
  <rect x="32" y="66" width="86" height="20" rx="10" fill="#7C5CFF" opacity=".15"/>
  <text x="75" y="80" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="11" font-weight="700" fill="#7C5CFF" text-anchor="middle">NEW · Agent</text>
  <text x="32" y="108" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#1B2A4A" text-anchor="start">로그인 API 개발</text>
  <rect x="32" y="120" width="40" height="16" rx="8" fill="#F59F00" opacity=".2"/>
  <circle cx="168" cy="128" r="10" fill="#C9D8F5"/>
  <rect x="20" y="162" width="170" height="96" rx="12" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="32" y="178" width="130" height="9" rx="4.5" fill="#C9D3E1"/>
  <rect x="32" y="196" width="100" height="7" rx="3.5" fill="#EEF2F7"/>
  <rect x="32" y="228" width="40" height="16" rx="8" fill="#F59F00" opacity=".2"/>
  <circle cx="168" cy="236" r="10" fill="#C9D8F5"/>
  <rect x="20" y="270" width="170" height="96" rx="12" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="32" y="286" width="130" height="9" rx="4.5" fill="#C9D3E1"/>
  <rect x="32" y="304" width="100" height="7" rx="3.5" fill="#EEF2F7"/>
  <rect x="32" y="336" width="40" height="16" rx="8" fill="#F59F00" opacity=".2"/>
  <circle cx="168" cy="344" r="10" fill="#C9D8F5"/>
  <rect x="216" y="6" width="190" height="366" rx="14" fill="#EBEFF5"/>
  <circle cx="234" cy="30" r="5" fill="#2F6FEB"/>
  <text x="246" y="35" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="900" fill="#1B2A4A" text-anchor="start">진행</text>
  <rect x="366" y="20" width="26" height="20" rx="10" fill="#FFFFFF"/>
  <text x="379" y="35" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="700" fill="#8A97AB" text-anchor="middle">3</text>
  <rect x="226" y="54" width="170" height="96" rx="12" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="238" y="70" width="130" height="9" rx="4.5" fill="#C9D3E1"/>
  <rect x="238" y="88" width="100" height="7" rx="3.5" fill="#EEF2F7"/>
  <rect x="238" y="120" width="40" height="16" rx="8" fill="#2F6FEB" opacity=".2"/>
  <circle cx="374" cy="128" r="10" fill="#C9D8F5"/>
  <rect x="226" y="162" width="170" height="96" rx="12" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="238" y="178" width="130" height="9" rx="4.5" fill="#C9D3E1"/>
  <rect x="238" y="196" width="100" height="7" rx="3.5" fill="#EEF2F7"/>
  <rect x="238" y="228" width="40" height="16" rx="8" fill="#2F6FEB" opacity=".2"/>
  <circle cx="374" cy="236" r="10" fill="#C9D8F5"/>
  <rect x="226" y="270" width="170" height="96" rx="12" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="238" y="286" width="130" height="9" rx="4.5" fill="#C9D3E1"/>
  <rect x="238" y="304" width="100" height="7" rx="3.5" fill="#EEF2F7"/>
  <rect x="238" y="336" width="40" height="16" rx="8" fill="#2F6FEB" opacity=".2"/>
  <circle cx="374" cy="344" r="10" fill="#C9D8F5"/>
</svg>
```

</details>

<a id="doc-tree"></a>

## 문서 트리 (Doc Tree)

- 폴더 · md 파일 목록 · 현재 문서 강조
- 함수: `doc_tree(x, y, groups, active, w=210)`
- 파일: `components/doc-tree.svg`

![문서 트리 (Doc Tree)](png/doc-tree.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="220" height="240" viewBox="0 0 220 240">
  <path d="M6 10 h8 l3 3 h9 v11 h-20 z" fill="#F59F00" opacity=".85"/>
  <text x="34" y="23" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="900" fill="#1B2A4A" text-anchor="start">기획</text>
  <rect x="26" y="43" width="12" height="15" rx="2" fill="none" stroke="#8A97AB" stroke-width="1.8"/>
  <text x="46" y="56" font-family="JetBrains Mono, Consolas, monospace" font-size="13" font-weight="500" fill="#5B6B82" text-anchor="start" xml:space="preserve">요구사항.md</text>
  <rect x="26" y="75" width="12" height="15" rx="2" fill="none" stroke="#8A97AB" stroke-width="1.8"/>
  <text x="46" y="88" font-family="JetBrains Mono, Consolas, monospace" font-size="13" font-weight="500" fill="#5B6B82" text-anchor="start" xml:space="preserve">화면정의.md</text>
  <path d="M6 118 h8 l3 3 h9 v11 h-20 z" fill="#F59F00" opacity=".85"/>
  <text x="34" y="131" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="900" fill="#1B2A4A" text-anchor="start">설계</text>
  <rect x="26" y="151" width="12" height="15" rx="2" fill="none" stroke="#8A97AB" stroke-width="1.8"/>
  <text x="46" y="164" font-family="JetBrains Mono, Consolas, monospace" font-size="13" font-weight="500" fill="#5B6B82" text-anchor="start" xml:space="preserve">아키텍처.md</text>
  <rect x="14" y="176" width="194" height="30" rx="8" fill="#E8F1FF"/>
  <rect x="26" y="183" width="12" height="15" rx="2" fill="none" stroke="#2F6FEB" stroke-width="1.8"/>
  <text x="46" y="196" font-family="JetBrains Mono, Consolas, monospace" font-size="13" font-weight="700" fill="#2F6FEB" text-anchor="start" xml:space="preserve">API.md</text>
</svg>
```

</details>

<a id="md-viewer"></a>

## 마크다운 뷰어 (Md Viewer)

- md 렌더링 화면 · 제목 · 목록 · 코드 블록 · 표
- 함수: `md_viewer(x, y, w, h, title, path)`
- 파일: `components/md-viewer.svg`

![마크다운 뷰어 (Md Viewer)](png/md-viewer.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="560" height="490" viewBox="0 0 560 490">
  <defs>
    <filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="6" flood-color="#1B2A4A" flood-opacity=".08"/></filter>
  </defs>
  <rect width="560" height="490" fill="#F4F6FA"/>
  <rect x="10" y="6" width="540" height="476" rx="16" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="10" y="6" width="540" height="44" rx="16" fill="#F7F9FC"/>
  <rect x="10" y="36" width="540" height="14" rx="0" fill="#F7F9FC"/>
  <text x="30" y="34" font-family="JetBrains Mono, Consolas, monospace" font-size="13" font-weight="500" fill="#8A97AB" text-anchor="start" xml:space="preserve">docs/설계/API.md</text>
  <rect x="458" y="16" width="72" height="24" rx="8" fill="#2F6FEB" opacity=".12"/>
  <text x="494" y="33" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="700" fill="#2F6FEB" text-anchor="middle">미리보기</text>
  <text x="38" y="90" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="24" font-weight="900" fill="#1B2A4A" text-anchor="start">API 설계</text>
  <rect x="38" y="104" width="484" height="1" rx="0" fill="#E3E8F0"/>
  <rect x="38" y="130" width="460" height="9" rx="4.5" fill="#DCE3EE"/>
  <rect x="38" y="148" width="400" height="9" rx="4.5" fill="#DCE3EE"/>
  <text x="38" y="182" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="17" font-weight="900" fill="#1B2A4A" text-anchor="start">## 주요 기능</text>
  <circle cx="44" cy="206" r="3" fill="#1B2A4A"/>
  <rect x="56" y="202" width="253" height="8" rx="4" fill="#DCE3EE"/>
  <circle cx="44" cy="230" r="3" fill="#1B2A4A"/>
  <rect x="56" y="226" width="207" height="8" rx="4" fill="#DCE3EE"/>
  <circle cx="44" cy="254" r="3" fill="#1B2A4A"/>
  <rect x="56" y="250" width="276" height="8" rx="4" fill="#DCE3EE"/>
  <rect x="38" y="286" width="484" height="74" rx="10" fill="#1B2A4A"/>
  <text x="54" y="312" font-family="JetBrains Mono, Consolas, monospace" font-size="13" font-weight="500" fill="#7CC8F5" text-anchor="start" xml:space="preserve">POST /api/tasks</text>
  <text x="54" y="334" font-family="JetBrains Mono, Consolas, monospace" font-size="13" font-weight="500" fill="#C9D3E1" text-anchor="start" xml:space="preserve">{ "title": "...", "status": "todo" }</text>
  <rect x="38" y="380" width="484" height="30" rx="6" fill="#F7F9FC"/>
  <rect x="50" y="391" width="72.6" height="8" rx="4" fill="#C9D3E1"/>
  <rect x="50" y="424" width="96.8" height="8" rx="4" fill="#EEF2F7"/>
  <rect x="50" y="452" width="96.8" height="8" rx="4" fill="#EEF2F7"/>
  <rect x="211.333" y="391" width="72.6" height="8" rx="4" fill="#C9D3E1"/>
  <rect x="211.333" y="424" width="96.8" height="8" rx="4" fill="#EEF2F7"/>
  <rect x="211.333" y="452" width="96.8" height="8" rx="4" fill="#EEF2F7"/>
  <rect x="372.667" y="391" width="72.6" height="8" rx="4" fill="#C9D3E1"/>
  <rect x="372.667" y="424" width="96.8" height="8" rx="4" fill="#EEF2F7"/>
  <rect x="372.667" y="452" width="96.8" height="8" rx="4" fill="#EEF2F7"/>
</svg>
```

</details>

<a id="code-block"></a>

## 코드 블록 (Code Block)

- 다크 배경 · 고정폭 글꼴 · 줄별 색
- 함수: `code_block(x, y, w, lines, title=None)`
- 파일: `components/code-block.svg`

![코드 블록 (Code Block)](png/code-block.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="380" height="140" viewBox="0 0 380 140">
  <rect x="0" y="0" width="380" height="120" rx="12" fill="#1B2A4A"/>
  <text x="16" y="24" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="13" font-weight="700" fill="#A9C3DC" text-anchor="start">연결 설정</text>
  <text x="16" y="60" font-family="JetBrains Mono, Consolas, monospace" font-size="13" font-weight="500" fill="#C9D3E1" text-anchor="start" xml:space="preserve">{ "mcpServers": {</text>
  <text x="16" y="82" font-family="JetBrains Mono, Consolas, monospace" font-size="13" font-weight="500" fill="#63E6BE" text-anchor="start" xml:space="preserve">    "pm": { "url": "http://localhost:8000/mcp" }</text>
  <text x="16" y="104" font-family="JetBrains Mono, Consolas, monospace" font-size="13" font-weight="500" fill="#C9D3E1" text-anchor="start" xml:space="preserve">} }</text>
</svg>
```

</details>

<a id="text-bubble"></a>

## 글자 말풍선 (Text Bubble)

- 실제 문장이 들어간 채팅 말풍선
- 함수: `text_bubble(x, y, lines, who='agent' | 'user', w=300)`
- 파일: `components/text-bubble.svg`

![글자 말풍선 (Text Bubble)](png/text-bubble.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="420" height="130" viewBox="0 0 420 130">
  <defs>
    <linearGradient id="primary" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4C8DFF"/><stop offset="1" stop-color="#2F6FEB"/></linearGradient>
  </defs>
  <rect x="100" y="0" width="220" height="42" rx="14" fill="url(#primary)"/>
  <text x="116" y="26" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="500" fill="#FFFFFF" text-anchor="start">Task 등록해줘</text>
  <rect x="0" y="62" width="300" height="64" rx="14" fill="#FFFFFF" stroke="#E3E8F0" stroke-width="1.5"/>
  <text x="16" y="88" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="500" fill="#1B2A4A" text-anchor="start">Task를 등록했어요.</text>
  <text x="16" y="110" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="500" fill="#1B2A4A" text-anchor="start">칸반보드에서 확인하세요.</text>
</svg>
```

</details>

<a id="page-dashboard"></a>

## 조합 예시 · 대시보드 화면

- header + sidebar + stat_tile + bar_chart + list_item + agent_panel
- 함수: 위 컴포넌트를 좌표만 바꿔 배치
- 파일: `components/page-dashboard.svg`

![조합 예시 · 대시보드 화면](png/page-dashboard.png)

<details><summary>SVG 코드</summary>

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="620" viewBox="0 0 1000 620">
  <defs>
    <linearGradient id="primary" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4C8DFF"/><stop offset="1" stop-color="#2F6FEB"/></linearGradient>
    <linearGradient id="agent" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7C5CFF"/><stop offset="1" stop-color="#2F6FEB"/></linearGradient>
    <filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="6" flood-color="#1B2A4A" flood-opacity=".08"/></filter>
  </defs>
  <rect x="0" y="0" width="1000" height="620" rx="0" fill="#F4F6FA"/>
  <rect x="0" y="0" width="1000" height="56" rx="0" fill="#FFFFFF"/>
  <rect x="0" y="56" width="1000" height="1" rx="0" fill="#E3E8F0"/>
  <rect x="18" y="13" width="30" height="30" rx="9" fill="url(#primary)"/>
  <path d="M26.1 34 L33 22 L39.9 34 Z" fill="#FFFFFF"/>
  <text x="58" y="35" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="17" font-weight="900" fill="#1B2A4A" text-anchor="start">업무 포털</text>
  <rect x="360" y="14" width="300" height="28" rx="14" fill="#F1F4F9"/>
  <text x="382" y="33" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="12" font-weight="500" fill="#8A97AB" text-anchor="start">검색</text>
  <circle cx="960" cy="28" r="14" fill="#C9D8F5"/>
  <rect x="0" y="57" width="180" height="563" rx="0" fill="#FFFFFF"/>
  <rect x="180" y="57" width="1" height="563" rx="0" fill="#E3E8F0"/>
  <rect x="10" y="72" width="160" height="38" rx="10" fill="#E8F1FF"/>
  <rect x="10" y="72" width="4" height="38" rx="2" fill="#2F6FEB"/>
  <rect x="26" y="84" width="16" height="16" rx="5" fill="none" stroke="#2F6FEB" stroke-width="2"/>
  <text x="52" y="98" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="15" font-weight="700" fill="#2F6FEB" text-anchor="start">대시보드</text>
  <rect x="26" y="128" width="16" height="16" rx="5" fill="none" stroke="#5B6B82" stroke-width="2"/>
  <text x="52" y="142" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="15" font-weight="500" fill="#5B6B82" text-anchor="start">페이지1</text>
  <rect x="26" y="172" width="16" height="16" rx="5" fill="none" stroke="#5B6B82" stroke-width="2"/>
  <text x="52" y="186" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="15" font-weight="500" fill="#5B6B82" text-anchor="start">페이지2</text>
  <rect x="26" y="216" width="16" height="16" rx="5" fill="none" stroke="#5B6B82" stroke-width="2"/>
  <text x="52" y="230" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="15" font-weight="500" fill="#5B6B82" text-anchor="start">페이지3</text>
  <rect x="26" y="260" width="16" height="16" rx="5" fill="none" stroke="#5B6B82" stroke-width="2"/>
  <text x="52" y="274" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="15" font-weight="500" fill="#5B6B82" text-anchor="start">사용자 설정</text>
  <text x="204" y="96" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="22" font-weight="900" fill="#1B2A4A" text-anchor="start">대시보드</text>
  <rect x="204" y="118" width="168" height="96" rx="16" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="222" y="134" width="34" height="34" rx="10" fill="#2F6FEB" opacity=".15"/>
  <circle cx="239" cy="151" r="7" fill="#2F6FEB"/>
  <rect x="222" y="174" width="84" height="11" rx="5.5" fill="#DCE3EE"/>
  <rect x="222" y="192" width="50.4" height="8" rx="4" fill="#EEF2F7"/>
  <rect x="386" y="118" width="168" height="96" rx="16" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="404" y="134" width="34" height="34" rx="10" fill="#12B886" opacity=".15"/>
  <circle cx="421" cy="151" r="7" fill="#12B886"/>
  <rect x="404" y="174" width="84" height="11" rx="5.5" fill="#DCE3EE"/>
  <rect x="404" y="192" width="50.4" height="8" rx="4" fill="#EEF2F7"/>
  <rect x="568" y="118" width="168" height="96" rx="16" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="586" y="134" width="34" height="34" rx="10" fill="#F59F00" opacity=".15"/>
  <circle cx="603" cy="151" r="7" fill="#F59F00"/>
  <rect x="586" y="174" width="84" height="11" rx="5.5" fill="#DCE3EE"/>
  <rect x="586" y="192" width="50.4" height="8" rx="4" fill="#EEF2F7"/>
  <rect x="204" y="230" width="350" height="366" rx="16" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="224" y="250" width="120" height="12" rx="6" fill="#DCE3EE"/>
  <rect x="224" y="418" width="28" height="154" rx="6" fill="#2F6FEB" opacity="0.35"/>
  <rect x="280.4" y="363" width="28" height="209" rx="6" fill="#2F6FEB" opacity="0.48"/>
  <rect x="336.8" y="451" width="28" height="121" rx="6" fill="#2F6FEB" opacity="0.61"/>
  <rect x="393.2" y="319" width="28" height="253" rx="6" fill="#2F6FEB" opacity="0.74"/>
  <rect x="449.6" y="385" width="28" height="187" rx="6" fill="#2F6FEB" opacity="0.87"/>
  <rect x="506" y="286" width="28" height="286" rx="6" fill="#2F6FEB" opacity="1.00"/>
  <rect x="568" y="230" width="172" height="366" rx="12" fill="#FFFFFF" filter="url(#shadow)"/>
  <rect x="584" y="250" width="80" height="10" rx="5" fill="#DCE3EE"/>
  <circle cx="596" cy="292" r="12" fill="#2F6FEB" opacity=".2"/>
  <rect x="618" y="282" width="75" height="10" rx="5" fill="#DCE3EE"/>
  <rect x="618" y="298" width="45" height="8" rx="4" fill="#EEF2F7"/>
  <circle cx="596" cy="342" r="12" fill="#12B886" opacity=".2"/>
  <rect x="618" y="332" width="75" height="10" rx="5" fill="#DCE3EE"/>
  <rect x="618" y="348" width="45" height="8" rx="4" fill="#EEF2F7"/>
  <circle cx="596" cy="392" r="12" fill="#F59F00" opacity=".2"/>
  <rect x="618" y="382" width="75" height="10" rx="5" fill="#DCE3EE"/>
  <rect x="618" y="398" width="45" height="8" rx="4" fill="#EEF2F7"/>
  <circle cx="596" cy="442" r="12" fill="#2F6FEB" opacity=".2"/>
  <rect x="618" y="432" width="75" height="10" rx="5" fill="#DCE3EE"/>
  <rect x="618" y="448" width="45" height="8" rx="4" fill="#EEF2F7"/>
  <circle cx="596" cy="492" r="12" fill="#12B886" opacity=".2"/>
  <rect x="618" y="482" width="75" height="10" rx="5" fill="#DCE3EE"/>
  <rect x="618" y="498" width="45" height="8" rx="4" fill="#EEF2F7"/>
  <circle cx="596" cy="542" r="12" fill="#F59F00" opacity=".2"/>
  <rect x="618" y="532" width="75" height="10" rx="5" fill="#DCE3EE"/>
  <rect x="618" y="548" width="45" height="8" rx="4" fill="#EEF2F7"/>
  <rect x="760" y="56" width="240" height="564" rx="0" fill="#FFFFFF"/>
  <rect x="760" y="56" width="1" height="564" rx="0" fill="#E3E8F0"/>
  <circle cx="788" cy="88" r="14" fill="url(#agent)"/>
  <path d="M788 78.9 l2.548 6.552 6.552 2.548 -6.552 2.548 -2.548 6.552 -2.548 -6.552 -6.552 -2.548 6.552 -2.548 z" fill="#FFFFFF"/>
  <text x="810" y="94" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="16" font-weight="900" fill="#1B2A4A" text-anchor="start">에이전트</text>
  <rect x="776" y="124" width="180" height="62" rx="16" fill="#FFFFFF" stroke="#E3E8F0" stroke-width="1.5"/>
  <rect x="794" y="140" width="130" height="9" rx="4.5" fill="#C9D3E1"/>
  <rect x="794" y="158" width="97.5" height="9" rx="4.5" fill="#C9D3E1"/>
  <rect x="820" y="200" width="164" height="44" rx="16" fill="url(#primary)"/>
  <rect x="838" y="216" width="114" height="9" rx="4.5" fill="#FFFFFF" opacity=".75"/>
  <rect x="776" y="258" width="190" height="80" rx="16" fill="#FFFFFF" stroke="#E3E8F0" stroke-width="1.5"/>
  <rect x="794" y="274" width="140" height="9" rx="4.5" fill="#C9D3E1"/>
  <rect x="794" y="292" width="105" height="9" rx="4.5" fill="#C9D3E1"/>
  <rect x="794" y="310" width="70" height="9" rx="4.5" fill="#C9D3E1"/>
  <rect x="772" y="560" width="216" height="48" rx="24" fill="#F1F4F9"/>
  <text x="794" y="590" font-family="Noto Sans KR, Malgun Gothic, sans-serif" font-size="14" font-weight="500" fill="#8A97AB" text-anchor="start">메시지 입력</text>
  <circle cx="962" cy="584" r="18" fill="url(#primary)"/>
  <path d="M954 584 H970 M964 577 L971 584 L964 591" stroke="#FFFFFF" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

</details>
