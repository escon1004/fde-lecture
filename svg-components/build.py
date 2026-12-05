"""SVG 디자인 컴포넌트 빌드 스크립트

실행:  python build.py
결과:  components/*.svg, png/*.png, README.md 생성
PNG 변환에는 Chrome(또는 Edge) headless를 사용한다.
"""
import os, shutil, subprocess, tempfile, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
SVG_DIR, PNG_DIR = ROOT / "components", ROOT / "png"
SVG_DIR.mkdir(exist_ok=True); PNG_DIR.mkdir(exist_ok=True)

# ---------------------------------------------------------------- 디자인 토큰
T = dict(
    bg="#F4F6FA", surface="#FFFFFF", primary="#2F6FEB", text="#1B2A4A",
    muted="#8A97AB", skeleton="#DCE3EE", skeleton_light="#EEF2F7", field="#F1F4F9",
    border="#E3E8F0", green="#12B886", orange="#F59F00", red="#F03E3E", purple="#7C5CFF",
)
FONT = "Noto Sans KR, Malgun Gothic, sans-serif"

DEFS = {
    "shadow": '<filter id="shadow" x="-10%" y="-10%" width="120%" height="130%">'
              '<feDropShadow dx="0" dy="3" stdDeviation="6" flood-color="#1B2A4A" flood-opacity=".08"/></filter>',
    "primary": '<linearGradient id="primary" x1="0" y1="0" x2="1" y2="1">'
               '<stop offset="0" stop-color="#4C8DFF"/><stop offset="1" stop-color="#2F6FEB"/></linearGradient>',
    "agent": '<linearGradient id="agent" x1="0" y1="0" x2="1" y2="1">'
             '<stop offset="0" stop-color="#7C5CFF"/><stop offset="1" stop-color="#2F6FEB"/></linearGradient>',
    "loginbg": '<linearGradient id="loginbg" x1="0" y1="0" x2="1" y2="1">'
               '<stop offset="0" stop-color="#E8F1FF"/><stop offset="1" stop-color="#F3EEFF"/></linearGradient>',
}

# ---------------------------------------------------------------- 기본 도형 헬퍼
def rect(x, y, w, h, fill, r=0, extra=""):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r:g}" fill="{fill}"{extra}/>'
def skel(x, y, w, h=10, c=T["skeleton"]):
    return rect(x, y, w, h, c, h / 2)
def text(x, y, s, size=16, weight=500, fill=T["text"], anchor="start"):
    return (f'<text x="{x:g}" y="{y:g}" font-family="{FONT}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>')
def card(x, y, w, h, r=12):
    return rect(x, y, w, h, T["surface"], r, ' filter="url(#shadow)"')

# ---------------------------------------------------------------- 컴포넌트
def button(x, y, label, w=140, kind="primary"):
    if kind == "primary":
        return [rect(x, y, w, 44, "url(#primary)", 12), text(x + w / 2, y + 28, label, 15, 700, "#FFFFFF", "middle")]
    return [f'<rect x="{x}" y="{y}" width="{w}" height="44" rx="12" fill="none" stroke="{T["primary"]}" stroke-width="2"/>',
            text(x + w / 2, y + 28, label, 15, 700, T["primary"], "middle")]

def input_field(x, y, label, w=320, value_dots=0):
    out = [text(x, y + 14, label, 13, 700, T["muted"]), rect(x, y + 24, w, 42, T["field"], 10)]
    out += [f'<circle cx="{x + 20 + i * 16}" cy="{y + 45}" r="4" fill="{T["muted"]}"/>' for i in range(value_dots)]
    return out

def toggle(x, y, on=True):
    c = T["primary"] if on else "#C9D3E1"
    cx = x + 30 if on else x + 12
    return [rect(x, y, 42, 24, c, 12), f'<circle cx="{cx}" cy="{y + 12}" r="9" fill="#FFFFFF"/>']

def checkbox(x, y, checked=True):
    if checked:
        return [rect(x, y, 22, 22, T["primary"], 6),
                f'<path d="M{x + 5} {y + 11} l4 4 8 -8" stroke="#FFFFFF" stroke-width="2.5" fill="none" stroke-linecap="round"/>']
    return [f'<rect x="{x}" y="{y}" width="22" height="22" rx="6" fill="none" stroke="#C9D3E1" stroke-width="2"/>']

def badge(x, y, label, color):
    w = sum(14 if ord(ch) > 127 else 8.5 for ch in label) + 20
    return [rect(x, y, w, 24, color, 12, ' opacity=".15"'), text(x + w / 2, y + 17, label, 13, 700, color, "middle")], w

def stat_tile(x, y, color, w=260, h=120):
    return [card(x, y, w, h, 16), rect(x + 18, y + 16, 34, 34, color, 10, ' opacity=".15"'),
            f'<circle cx="{x + 35}" cy="{y + 33}" r="7" fill="{color}"/>',
            skel(x + 18, y + h - 40, w * .5, 11), skel(x + 18, y + h - 22, w * .3, 8, T["skeleton_light"])]

def bar_chart(x, y, values, w=380, h=280):
    out = [card(x, y, w, h, 16), skel(x + 20, y + 20, 120, 12)]
    n = len(values); bw = 28; gap = (w - 40 - n * bw) / (n - 1)
    top = max(values); base = y + h - 24; maxh = h - 80
    for i, v in enumerate(values):
        bh = maxh * v / top
        out.append(rect(x + 20 + i * (bw + gap), base - bh, bw, bh, T["primary"], 6, f' opacity="{0.35 + 0.65 * i / max(n - 1, 1):.2f}"'))
    return out

def list_item(x, y, color, w=300):
    return [f'<circle cx="{x + 12}" cy="{y + 12}" r="12" fill="{color}" opacity=".2"/>',
            skel(x + 34, y + 2, w * .5, 10), skel(x + 34, y + 18, w * .3, 8, T["skeleton_light"])]

def chat_bubble(x, y, who="agent", lines=2, w=280):
    h = 26 + lines * 18
    if who == "agent":
        out = [rect(x, y, w, h, T["surface"], 16, f' stroke="{T["border"]}" stroke-width="1.5"')]
        out += [skel(x + 18, y + 16 + i * 18, (w - 50) * (1 - i * .25), 9, "#C9D3E1") for i in range(lines)]
    else:
        out = [rect(x, y, w, h, "url(#primary)", 16)]
        out += [rect(x + 18, y + 16 + i * 18, (w - 50) * (1 - i * .25), 9, "#FFFFFF", 4.5, ' opacity=".75"') for i in range(lines)]
    return out

def message_input(x, y, w=360):
    return [rect(x, y, w, 48, T["field"], 24), text(x + 22, y + 30, "메시지 입력", 14, 500, T["muted"]),
            f'<circle cx="{x + w - 26}" cy="{y + 24}" r="18" fill="url(#primary)"/>',
            f'<path d="M{x + w - 34} {y + 24} H{x + w - 18} M{x + w - 24} {y + 17} L{x + w - 17} {y + 24} L{x + w - 24} {y + 31}" '
            f'stroke="#FFFFFF" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>']

def logo(x, y, s=30):
    return [rect(x, y, s, s, "url(#primary)", s * .3),
            f'<path d="M{x + s * .27:g} {y + s * .7:g} L{x + s * .5:g} {y + s * .3:g} L{x + s * .73:g} {y + s * .7:g} Z" fill="#FFFFFF"/>']

def agent_icon(cx, cy, r=14, fill="url(#agent)", star="#FFFFFF"):
    k = r * .65
    return [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"/>',
            f'<path d="M{cx} {cy - k:g} l{k*.28:g} {k*.72:g} {k*.72:g} {k*.28:g} -{k*.72:g} {k*.28:g} -{k*.28:g} {k*.72:g} '
            f'-{k*.28:g} -{k*.72:g} -{k*.72:g} -{k*.28:g} {k*.72:g} -{k*.28:g} z" fill="{star}"/>']

def header(w=1000, title="업무 포털"):
    return ([rect(0, 0, w, 56, T["surface"]), rect(0, 56, w, 1, T["border"])] + logo(18, 13) +
            [text(58, 35, title, 17, 900), rect(w * .36, 14, w * .3, 28, T["field"], 14),
             text(w * .36 + 22, 33, "검색", 12, 500, T["muted"]),
             f'<circle cx="{w - 40}" cy="28" r="14" fill="#C9D8F5"/>'])

def sidebar(items, active, h=563, group=None, y0=0):
    out = [rect(0, y0, 180, h, T["surface"]), rect(180, y0, 1, h, T["border"])]
    top = y0 + 35
    if group:
        out.append(text(22, y0 + 33, group, 12, 700, T["muted"])); top = y0 + 65
    for i, m in enumerate(items):
        y = top + i * 44; on = m == active; c = T["primary"] if on else "#5B6B82"
        if on:
            out += [rect(10, y - 20, 160, 38, "#E8F1FF", 10), rect(10, y - 20, 4, 38, T["primary"], 2)]
        out += [f'<rect x="26" y="{y - 8}" width="16" height="16" rx="5" fill="none" stroke="{c}" stroke-width="2"/>',
                text(52, y + 6, m, 15, 700 if on else 500, c)]
    return out

def agent_panel(x=0, y=0, w=240, h=564):
    out = [rect(x, y, w, h, T["surface"]), rect(x, y, 1, h, T["border"])]
    out += agent_icon(x + 28, y + 32) + [text(x + 50, y + 38, "에이전트", 16, 900)]
    out += chat_bubble(x + 16, y + 68, "agent", 2, 180)
    out += chat_bubble(x + 60, y + 144, "user", 1, 164)
    out += chat_bubble(x + 16, y + 202, "agent", 3, 190)
    out += message_input(x + 12, y + h - 60, w - 24)
    return out

def login_card(x, y):
    out = [card(x, y, 340, 440, 20)] + logo(x + 146, y + 34, 48)
    out += [text(x + 170, y + 116, "로그인", 26, 900, T["text"], "middle")]
    out += input_field(x + 40, y + 144, "아이디", 260)
    out += input_field(x + 40, y + 222, "비밀번호", 260, 6)
    out += button(x + 40, y + 312, "로그인", 260)
    out += [skel(x + 100, y + 392, 140, 8)]
    return out

def kanban_card(x, y, color):
    return [card(x, y, 150, 96), skel(x + 14, y + 18, 110, 9, "#C9D3E1"), skel(x + 14, y + 36, 80, 7, T["skeleton_light"]),
            rect(x + 14, y + 60, 40, 18, color, 9, ' opacity=".18"'), f'<circle cx="{x + 130}" cy="{y + 70}" r="10" fill="#C9D8F5"/>']

def progress_card(x, y, label, value, color, w=240):
    return [card(x, y, w, 130), text(x + 20, y + 32, label, 15, 700), text(x + w - 20, y + 64, f"{int(value * 100)}%", 20, 900, color, "end"),
            skel(x + 20, y + 82, w - 40, 14, T["skeleton_light"]), rect(x + 20, y + 82, (w - 40) * value, 14, color, 7),
            skel(x + 20, y + 110, 100, 7, T["skeleton_light"])]

def table_row(x, y, status, color, w=520):
    out = checkbox(x, y, False) + [skel(x + 36, y + 6, 90, 9), skel(x + 150, y + 6, 80, 9, T["skeleton_light"])]
    b, _ = badge(x + 270, y - 1, status, color)
    return out + b + [skel(x + 400, y + 6, 70, 9, T["skeleton_light"]), rect(x, y + 34, w, 1, T["skeleton_light"])]

# ---------------------------------------------------------------- SVG 파일 만들기
def svg(w, h, elements, defs=(), bg=None):
    lines = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">']
    if defs:
        lines.append("  <defs>")
        lines += [f"    {DEFS[d]}" for d in defs]
        lines.append("  </defs>")
    if bg:
        lines.append(f'  <rect width="{w}" height="{h}" fill="{bg}"/>')
    lines += [f"  {e}" for e in elements]
    lines.append("</svg>")
    return "\n".join(lines)

def build_components():
    C = []  # (id, 제목, 설명, 사용법, svg)
    def add(cid, title, desc, usage, s):
        (SVG_DIR / f"{cid}.svg").write_text(s, encoding="utf-8"); C.append((cid, title, desc, usage, s))

    add("button", "버튼 (Button)", "주요 동작 버튼 · 보조(외곽선) 버튼",
        "`button(x, y, label, w=140, kind='primary' | 'outline')`",
        svg(320, 44, button(0, 0, "저장") + button(170, 0, "취소", kind="outline"), ["primary"]))
    add("input", "입력 필드 (Input)", "라벨 + 입력 상자 · 비밀번호는 점(●)으로 표시",
        "`input_field(x, y, label, w=320, value_dots=0)`",
        svg(320, 150, input_field(0, 0, "이메일") + input_field(0, 82, "비밀번호", value_dots=6)))
    add("toggle", "토글 스위치 (Toggle)", "켜짐 / 꺼짐 두 가지 상태",
        "`toggle(x, y, on=True)`", svg(100, 24, toggle(0, 0, True) + toggle(58, 0, False)))
    add("checkbox", "체크박스 (Checkbox)", "선택 / 미선택", "`checkbox(x, y, checked=True)`",
        svg(60, 22, checkbox(0, 0, True) + checkbox(38, 0, False)))
    b1, w1 = badge(0, 0, "진행", T["primary"]); b2, w2 = badge(w1 + 10, 0, "완료", T["green"]); b3, _ = badge(w1 + w2 + 20, 0, "대기", T["orange"])
    add("badge", "상태 배지 (Badge)", "상태 색상 = 연한 배경 + 진한 글자 · 글자 수에 맞춰 폭 자동 계산",
        "`badge(x, y, label, color)` → (요소 목록, 폭)", svg(200, 24, b1 + b2 + b3))
    add("stat-tile", "요약 타일 (Stat Tile)", "대시보드 상단 숫자 요약 · 아이콘 색으로 구분",
        "`stat_tile(x, y, color, w=260, h=120)`",
        svg(860, 140, sum([stat_tile(10 + i * 280, 6, c) for i, c in enumerate([T["primary"], T["green"], T["orange"]])], []), ["shadow"]))
    add("bar-chart", "막대 차트 (Bar Chart)", "값 목록 → 막대 높이 자동 계산 · 오른쪽으로 갈수록 진하게",
        "`bar_chart(x, y, values, w=380, h=280)`",
        svg(400, 300, bar_chart(10, 6, [140, 190, 110, 230, 170, 260]), ["shadow"]))
    add("list-item", "리스트 항목 (List Item)", "아이콘 원 + 제목·부제 자리(스켈레톤)",
        "`list_item(x, y, color, w=300)`",
        svg(300, 150, sum([list_item(0, i * 50, c) for i, c in enumerate([T["primary"], T["green"], T["orange"]])], [])))
    add("table-row", "테이블 행 (Table Row)", "체크박스 + 텍스트 자리 + 상태 배지 + 구분선",
        "`table_row(x, y, status, color, w=520)`",
        svg(520, 140, sum([table_row(0, 4 + i * 46, s, c) for i, (s, c) in enumerate([("진행", T["primary"]), ("완료", T["green"]), ("대기", T["orange"])])], [])))
    add("chat-bubble", "채팅 말풍선 (Chat Bubble)", "에이전트 = 흰색 왼쪽 · 사용자 = 파란 그라데이션 오른쪽",
        "`chat_bubble(x, y, who='agent' | 'user', lines=2, w=280)`",
        svg(360, 200, chat_bubble(0, 0, "agent", 2) + chat_bubble(80, 76, "user", 1) + chat_bubble(0, 134, "agent", 2, 300), ["primary"]))
    add("message-input", "메시지 입력창 (Message Input)", "둥근 입력창 + 전송 버튼",
        "`message_input(x, y, w=360)`", svg(360, 48, message_input(0, 0), ["primary"]))
    add("header", "상단 헤더 (Header)", "로고 · 서비스 이름 · 검색 · 프로필",
        "`header(w=1000, title='업무 포털')`", svg(1000, 57, header(), ["primary"]))
    add("sidebar", "좌측 메뉴 (Sidebar)", "메뉴 목록 · 현재 메뉴 강조 · 그룹 이름(선택)",
        "`sidebar(items, active, h=563, group=None)`",
        svg(181, 260, sidebar(["대시보드", "페이지1", "페이지2", "페이지3", "사용자 설정"], "대시보드", 260)))
    add("agent-panel", "에이전트 채팅창 (Agent Panel)", "말풍선 + 메시지 입력창 조합 · 화면 우측 고정",
        "`agent_panel(x=0, y=0, w=240, h=564)`", svg(240, 420, agent_panel(0, 0, 240, 420), ["primary", "agent"]))
    add("login-card", "로그인 카드 (Login Card)", "로고 + 입력 필드 2개 + 버튼 조합",
        "`login_card(x, y)`", svg(380, 480, login_card(20, 16), ["primary", "shadow"], T["bg"]))
    add("kanban-card", "칸반 카드 (Kanban Card)", "보드 화면의 작업 카드 · 색 태그 + 담당자 원",
        "`kanban_card(x, y, color)`",
        svg(520, 120, sum([kanban_card(10 + i * 170, 8, c) for i, c in enumerate([T["orange"], T["primary"], T["green"]])], []), ["shadow"], T["bg"]))
    add("progress-card", "사용량 카드 (Progress Card)", "라벨 + 퍼센트 + 진행 막대",
        "`progress_card(x, y, label, value, color, w=240)`",
        svg(780, 150, sum([progress_card(10 + i * 256, 8, l, v, c) for i, (l, v, c) in enumerate([("CPU", .42, T["primary"]), ("메모리", .68, T["purple"]), ("저장공간", .81, T["orange"])])], []), ["shadow"], T["bg"]))

    # 조합 예시: 대시보드 화면
    menu = ["대시보드", "페이지1", "페이지2", "페이지3", "사용자 설정"]
    page = [rect(0, 0, 1000, 620, T["bg"])] + header() + sidebar(menu, "대시보드", 563, y0=57)
    page += [text(204, 96, "대시보드", 22, 900)]
    page += sum([stat_tile(204 + i * 182, 118, c, 168, 96) for i, c in enumerate([T["primary"], T["green"], T["orange"]])], [])
    page += bar_chart(204, 230, [140, 190, 110, 230, 170, 260], 350, 366)
    page += [card(568, 230, 172, 366), skel(584, 250, 80, 10)]
    page += sum([list_item(584, 280 + i * 50, [T["primary"], T["green"], T["orange"]][i % 3], 150) for i in range(6)], [])
    page += agent_panel(760, 56, 240, 564)
    add("page-dashboard", "조합 예시 · 대시보드 화면", "header + sidebar + stat_tile + bar_chart + list_item + agent_panel",
        "위 컴포넌트를 좌표만 바꿔 배치", svg(1000, 620, page, ["primary", "agent", "shadow"]))
    return C

# ---------------------------------------------------------------- PNG 변환 (Chrome headless)
def find_chrome():
    for p in [r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
              "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]:
        if os.path.exists(p): return p
    return shutil.which("google-chrome") or shutil.which("chromium")

def to_png(cid, s, pad=24):
    import re
    w, h = map(int, re.search(r'width="(\d+)" height="(\d+)"', s).groups())
    html = (f'<!doctype html><meta charset=utf-8><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap" rel=stylesheet>'
            f'<style>html,body{{margin:0;background:{T["bg"]}}}body{{padding:{pad}px}}svg{{display:block}}</style>{s}')
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / "c.html"; f.write_text(html, encoding="utf-8")
        subprocess.run([find_chrome(), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                        f"--window-size={w + pad * 2},{h + pad * 2}", "--virtual-time-budget=4000",
                        f"--screenshot={PNG_DIR / (cid + '.png')}", f.as_uri()], capture_output=True)

# ---------------------------------------------------------------- README.md
def build_md(C, pages=()):
    md = ["# SVG 디자인 컴포넌트", "",
          "6장 화면 디자인 예시에서 쓴 SVG를 **재사용 가능한 컴포넌트**로 나눈 모음", "",
          "- `components/` : 컴포넌트별 SVG 파일",
          "- `png/` : PNG 변환 이미지",
          "- `build.py` : 기본 컴포넌트 함수 · SVG / PNG / README 생성 (`python build.py`)",
          "- `pm_design.py` : 실습 06 추가 컴포넌트 + 프로젝트 관리 시스템 화면 조합",
          "- `pages/` : 조합한 화면 SVG", "",
          "## 사용 방법", "",
          "- 컴포넌트 = **좌표(x, y)와 옵션을 받아 SVG 요소 목록을 돌려주는 함수**",
          "- 화면 = 컴포넌트 함수를 좌표만 바꿔 여러 번 호출해서 조합",
          "- 회색 둥근 막대 = 실제 텍스트가 들어갈 자리 (스켈레톤)",
          "- 그림자 · 그라데이션은 `<defs>` 안에 한 번만 정의하고 `url(#id)`로 참조", "",
          "## 디자인 토큰", "", "| 이름 | 값 | 용도 |", "|---|---|---|"]
    use = dict(bg="화면 배경", surface="카드 · 패널 배경", primary="주요 색 · 버튼 · 활성 메뉴", text="본문 글자",
               muted="보조 글자 · 플레이스홀더", skeleton="텍스트 자리 막대", skeleton_light="보조 텍스트 자리", field="입력 상자 배경",
               border="구분선", green="완료 · 정상", orange="대기 · 주의", red="알림 · 위험", purple="에이전트 · 보조 강조")
    md += [f"| `{k}` | `{v}` | {use[k]} |" for k, v in T.items()]
    md += ["", "### 공통 `<defs>`", "", "```svg", "<defs>"] + [f"  {v}" for v in DEFS.values()] + ["</defs>", "```", ""]
    md += ["## 컴포넌트 목록", ""] + [f"{i+1}. [{c[1]}](#{c[0]})" for i, c in enumerate(C)] + [""]
    for cid, title, desc, usage, s in C:
        md += [f'<a id="{cid}"></a>', "", f"## {title}", "", f"- {desc}", f"- 함수: {usage}", f"- 파일: `components/{cid}.svg`", "",
               f"![{title}](png/{cid}.png)", "", "<details><summary>SVG 코드</summary>", "", "```svg", s, "```", "", "</details>", ""]
    (ROOT / "README.md").write_text("\n".join(md), encoding="utf-8")

if __name__ == "__main__":
    import pm_design
    comps = build_components()
    extra = pm_design.new_components()
    for cid, *_, s in extra:
        (SVG_DIR / f"{cid}.svg").write_text(s, encoding="utf-8")
    comps = comps[:-1] + extra + comps[-1:]          # 조합 예시는 맨 뒤
    pages = pm_design.page_svgs()
    (ROOT / "pages").mkdir(exist_ok=True)
    for pid, _, s, _ in pages:
        (ROOT / "pages" / f"{pid}.svg").write_text(s, encoding="utf-8")
    for cid, *_, s in comps:
        to_png(cid, s)
    for pid, _, s, _ in pages:
        to_png(pid, s)
    build_md(comps, pages)
    print(f"컴포넌트 {len(comps)}개 · 화면 {len(pages)}개 생성 완료")
