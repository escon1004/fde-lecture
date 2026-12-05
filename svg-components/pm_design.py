"""실습 06 · 개발 프로젝트 관리 시스템 디자인

build.py의 기본 컴포넌트 + 이 파일의 추가 컴포넌트로 화면을 조합한다.
실행은 build.py가 함께 처리한다 (python build.py).
"""
from build import (T, FONT, rect, skel, text, card, button, input_field, toggle, badge, stat_tile,
                   list_item, chat_bubble, message_input, logo, agent_icon, header, sidebar, agent_panel, svg)

MONO = "JetBrains Mono, Consolas, monospace"

def mono(x, y, s, size=14, fill=T["text"], weight=500, anchor="start"):
    return (f'<text x="{x:g}" y="{y:g}" font-family="{MONO}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" xml:space="preserve">{s}</text>')

# ================================================================ 추가 컴포넌트
def tabs(x, y, items, active):
    """탭 · 현재 탭은 흰 바탕 + 굵은 글자"""
    widths = [sum(15 if ord(c) > 127 else 9 for c in s) + 32 for s in items]
    out = [rect(x, y, sum(widths) + 8, 38, "#E9EDF3", 12)]
    cx = x + 4
    for s, w in zip(items, widths):
        on = s == active
        if on:
            out.append(rect(cx, y + 4, w, 30, T["surface"], 9, ' filter="url(#shadow)"'))
        out.append(text(cx + w / 2, y + 24, s, 14, 700 if on else 500, T["text"] if on else T["muted"], "middle"))
        cx += w
    return out

def select(x, y, label, value, w=280, value_mono=False):
    """라벨 + 선택 상자(▾)"""
    v = mono(x + 16, y + 50, value, 14) if value_mono else text(x + 16, y + 50, value, 14, 500)
    return [text(x, y + 14, label, 13, 700, T["muted"]), rect(x, y + 24, w, 42, T["field"], 10), v,
            f'<path d="M{x + w - 26} {y + 41} l6 6 6 -6" stroke="{T["muted"]}" stroke-width="2" fill="none" stroke-linecap="round"/>']

def text_field(x, y, label, value, w=280, value_mono=False):
    """라벨 + 값이 들어 있는 입력 상자"""
    v = mono(x + 16, y + 50, value, 14) if value_mono else text(x + 16, y + 50, value, 14, 500)
    return [text(x, y + 14, label, 13, 700, T["muted"]), rect(x, y + 24, w, 42, T["field"], 10), v]

def avatar_group(x, y, n=3, r=12):
    """겹친 프로필 원"""
    cols = ["#C9D8F5", "#D3F0E6", "#FCE7C8", "#E5DBFF"]
    return [f'<circle cx="{x + i * (r * 1.4):g}" cy="{y}" r="{r}" fill="{cols[i % 4]}" stroke="#FFFFFF" stroke-width="2.5"/>' for i in range(n)]

def progress_bar(x, y, w, value, color, h=10):
    return [skel(x, y, w, h, T["skeleton_light"]), rect(x, y, max(w * value, h), h, color, h / 2)]

def project_card(x, y, name, value, color, status, w=272, h=190):
    """프로젝트 카드 · 이름 · 진행률 · 상태 · 참여자"""
    b, _ = badge(x + w - 70, y + 20, status, color)
    return ([card(x, y, w, h, 16), rect(x + 20, y + 20, 36, 36, color, 10, ' opacity=".15"'),
             f'<rect x="{x + 30}" y="{y + 30}" width="16" height="16" rx="4" fill="{color}"/>',
             text(x + 68, y + 44, name, 17, 900)] + b +
            [skel(x + 20, y + 76, w - 60, 9), skel(x + 20, y + 94, w - 110, 9, T["skeleton_light"]),
             text(x + 20, y + 132, "진행률", 12, 700, T["muted"]), text(x + w - 20, y + 132, f"{int(value * 100)}%", 14, 900, color, "end")] +
            progress_bar(x + 20, y + 142, w - 40, value, color) + avatar_group(x + 32, y + h - 22, 3, 11))

def gantt_chart(x, y, w, h, rows, days=14, today=6):
    """간트차트 · rows = [(작업 이름, 시작일, 기간, 색, 진행률)]"""
    lw = 150; cw = (w - lw - 20) / days; top = y + 56
    out = [card(x, y, w, h, 16), rect(x, y, w, 44, "#F7F9FC", 16), rect(x, y + 30, w, 14, "#F7F9FC")]
    out.append(text(x + 20, y + 28, "작업", 13, 700, T["muted"]))
    for d in range(days):
        cx = x + lw + d * cw
        out.append(text(cx + cw / 2, y + 28, str(d + 1), 12, 700, T["primary"] if d == today else T["muted"], "middle"))
        if d % 7 in (5, 6):
            out.append(rect(cx, y + 44, cw, h - 44, "#F7F9FC"))
    rh = (h - 70) / len(rows)
    for i, (name, s, ln, c, v) in enumerate(rows):
        ry = top + i * rh
        out.append(text(x + 20, ry + rh / 2 + 5, name, 13, 500))
        bx, bw = x + lw + s * cw + 3, ln * cw - 6
        out += [rect(bx, ry + rh / 2 - 10, bw, 20, c, 6, ' opacity=".22"'), rect(bx, ry + rh / 2 - 10, bw * v, 20, c, 6)]
        if i < len(rows) - 1:
            out.append(rect(x + 16, ry + rh, w - 32, 1, T["skeleton_light"]))
    tx = x + lw + today * cw + cw / 2
    out += [f'<path d="M{tx} {y + 44} V{y + h - 8}" stroke="{T["red"]}" stroke-width="2" stroke-dasharray="4 4"/>',
            f'<circle cx="{tx}" cy="{y + 44}" r="4" fill="{T["red"]}"/>']
    return out

def task_card(x, y, color, w=170, new=False, title=None):
    """칸반 작업 카드 · new=True면 'NEW · Agent' 표시"""
    h = 96
    out = [card(x, y, w, h)]
    if new:
        out += [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="none" stroke="{T["purple"]}" stroke-width="2"/>',
                rect(x + 12, y + 12, 86, 20, T["purple"], 10, ' opacity=".15"'), text(x + 55, y + 26, "NEW · Agent", 11, 700, T["purple"], "middle")]
        out.append(text(x + 12, y + 54, title or "", 13, 700) if title else skel(x + 12, y + 46, w - 40, 9, "#C9D3E1"))
    else:
        out += [skel(x + 12, y + 16, w - 40, 9, "#C9D3E1"), skel(x + 12, y + 34, w - 70, 7, T["skeleton_light"])]
    out += [rect(x + 12, y + 66, 40, 16, color, 8, ' opacity=".2"'), f'<circle cx="{x + w - 22}" cy="{y + 74}" r="10" fill="#C9D8F5"/>']
    return out

def kanban_column(x, y, title, color, n, w=190, h=470, new_title=None):
    """칸반 열 · 제목 · 개수 · 작업 카드 n개"""
    out = [rect(x, y, w, h, "#EBEFF5", 14), f'<circle cx="{x + 18}" cy="{y + 24}" r="5" fill="{color}"/>',
           text(x + 30, y + 29, title, 14, 900), rect(x + w - 40, y + 14, 26, 20, T["surface"], 10),
           text(x + w - 27, y + 29, str(n + (1 if new_title else 0)), 12, 700, T["muted"], "middle")]
    cy = y + 48
    if new_title:
        out += task_card(x + 10, cy, color, w - 20, True, new_title); cy += 108
    for _ in range(n):
        out += task_card(x + 10, cy, color, w - 20); cy += 108
    return out

def doc_tree(x, y, groups, active, w=210):
    """문서 트리 · groups = [(폴더, [파일...])]"""
    out = []; cy = y
    for folder, files in groups:
        out += [f'<path d="M{x} {cy + 4} h8 l3 3 h9 v11 h-20 z" fill="{T["orange"]}" opacity=".85"/>', text(x + 28, cy + 17, folder, 14, 900)]
        cy += 34
        for f in files:
            on = f == active
            if on:
                out.append(rect(x + 8, cy - 4, w - 16, 30, "#E8F1FF", 8))
            out += [f'<rect x="{x + 20}" y="{cy + 3}" width="12" height="15" rx="2" fill="none" stroke="{T["primary"] if on else T["muted"]}" stroke-width="1.8"/>',
                    mono(x + 40, cy + 16, f, 13, T["primary"] if on else "#5B6B82", 700 if on else 500)]
            cy += 32
        cy += 10
    return out

def md_viewer(x, y, w, h, title, path):
    """마크다운 뷰어 · 제목 · 문단 · 목록 · 코드 블록 · 표"""
    out = [card(x, y, w, h, 16), rect(x, y, w, 44, "#F7F9FC", 16), rect(x, y + 30, w, 14, "#F7F9FC"),
           mono(x + 20, y + 28, path, 13, T["muted"]), rect(x + w - 92, y + 10, 72, 24, T["primary"], 8, ' opacity=".12"'),
           text(x + w - 56, y + 27, "미리보기", 12, 700, T["primary"], "middle")]
    px = x + 28; cy = y + 84
    out += [text(px, cy, title, 24, 900), rect(px, cy + 14, w - 56, 1, T["border"])]
    cy += 40
    out += [skel(px, cy, w - 80, 9), skel(px, cy + 18, w - 140, 9)]
    cy += 52
    out += [text(px, cy, "## 주요 기능", 17, 900)]
    for i, wd in enumerate([.55, .45, .6]):
        out += [f'<circle cx="{px + 6}" cy="{cy + 24 + i * 24}" r="3" fill="{T["text"]}"/>', skel(px + 18, cy + 20 + i * 24, (w - 80) * wd, 8)]
    cy += 104
    out += [rect(px, cy, w - 56, 74, "#1B2A4A", 10), mono(px + 16, cy + 26, "POST /api/tasks", 13, "#7CC8F5"),
            mono(px + 16, cy + 48, '{ "title": "...", "status": "todo" }', 13, "#C9D3E1")]
    cy += 94
    cols = (w - 56) / 3
    out.append(rect(px, cy, w - 56, 30, "#F7F9FC", 6))
    for j in range(3):
        out.append(skel(px + 12 + j * cols, cy + 11, cols * .45, 8, "#C9D3E1"))
        for r in range(2):
            out.append(skel(px + 12 + j * cols, cy + 44 + r * 28, cols * .6, 8, T["skeleton_light"]))
    return out

def code_block(x, y, w, lines, title=None):
    """다크 코드 블록 · lines = [(텍스트, 색)]"""
    h = 24 + len(lines) * 22 + (30 if title else 0)
    out = [rect(x, y, w, h, "#1B2A4A", 12)]
    cy = y + 30
    if title:
        out += [text(x + 16, y + 24, title, 13, 700, "#A9C3DC")]; cy += 30
    for s, c in lines:
        out.append(mono(x + 16, cy, s, 13, c)); cy += 22
    return out

def status_dot(x, y, label, color=T["green"]):
    return [f'<circle cx="{x}" cy="{y}" r="5" fill="{color}"/>', text(x + 12, y + 5, label, 13, 700, color)]

def slider(x, y, label, value, w=280, shown="0.3"):
    return [text(x, y + 14, label, 13, 700, T["muted"]), text(x + w, y + 14, shown, 13, 900, T["text"], "end"),
            skel(x, y + 34, w, 6, T["skeleton_light"]), rect(x, y + 34, w * value, 6, T["primary"], 3),
            f'<circle cx="{x + w * value}" cy="{y + 37}" r="9" fill="#FFFFFF" stroke="{T["primary"]}" stroke-width="3"/>']

def text_bubble(x, y, lines, who="agent", w=300):
    """실제 글자가 들어간 말풍선"""
    h = 20 + len(lines) * 22
    fill = T["surface"] if who == "agent" else "url(#primary)"
    col = T["text"] if who == "agent" else "#FFFFFF"
    line = f' stroke="{T["border"]}" stroke-width="1.5"' if who == "agent" else ""
    out = [rect(x, y, w, h, fill, 14, line)]
    out += [text(x + 16, y + 26 + i * 22, s, 14, 500, col) for i, s in enumerate(lines)]
    return out

def project_select(x, y, name, color, w=160, open_=False, items=()):
    """프로젝트 선택 드롭다운 · open_=True면 목록 펼침"""
    out = [rect(x, y, w, 40, T["field"], 10), rect(x + 12, y + 13, 14, 14, color, 4),
           text(x + 34, y + 26, name, 14, 900),
           f'<path d="M{x + w - 24} {y + 17} l6 6 6 -6" stroke="{T["muted"]}" stroke-width="2" fill="none" stroke-linecap="round"/>']
    if open_:
        h = 16 + len(items) * 36 + 40
        out.append(rect(x, y + 46, w + 40, h, T["surface"], 12, ' filter="url(#shadow)"'))
        out.append(f'<rect x="{x}" y="{y + 46}" width="{w + 40}" height="{h}" rx="12" fill="none" stroke="{T["border"]}"/>')
        cy = y + 54
        for nm, c in items:
            on = nm == name
            if on:
                out.append(rect(x + 6, cy, w + 28, 32, "#E8F1FF", 8))
            out += [rect(x + 16, cy + 9, 14, 14, c, 4), text(x + 40, cy + 21, nm, 14, 700 if on else 500, T["primary"] if on else T["text"])]
            if on:
                out.append(f'<path d="M{x + w + 12} {cy + 16} l4 4 8 -8" stroke="{T["primary"]}" stroke-width="2.5" fill="none" stroke-linecap="round"/>')
            cy += 36
        out += [rect(x + 12, cy + 4, w + 16, 1, T["border"]), text(x + 16, cy + 30, "+ 새 프로젝트", 14, 700, T["primary"])]
    return out

PROJECTS = [("프로젝트 A", T["primary"]), ("프로젝트 B", T["orange"]), ("프로젝트 C", T["green"]), ("프로젝트 D", T["purple"])]

def pm_sidebar(active, open_=False):
    """좌측 메뉴 · 상단 프로젝트 드롭다운 + 메뉴 + 관리 그룹"""
    out = [rect(0, 57, 180, 563, T["surface"]), rect(180, 57, 1, 563, T["border"]),
           text(22, 86, "프로젝트", 12, 700, T["muted"])]
    def item(m, y):
        on = m == active; c = T["primary"] if on else "#5B6B82"
        o = []
        if on:
            o += [rect(10, y - 18, 160, 36, "#E8F1FF", 10), rect(10, y - 18, 4, 36, T["primary"], 2)]
        return o + [f'<rect x="26" y="{y - 8}" width="16" height="16" rx="5" fill="none" stroke="{c}" stroke-width="2"/>',
                    text(52, y + 6, m, 15, 700 if on else 500, c)]
    for i, m in enumerate(MENU):
        out += item(m, 162 + i * 40)
    out += [rect(16, 400, 148, 1, T["border"]), text(22, 426, "관리", 12, 700, T["muted"])]
    for i, m in enumerate(ADMIN_MENU):
        out += item(m, 456 + i * 40)
    out += [rect(16, 132, 148, 1, T["border"])]
    out += project_select(10, 94, "프로젝트 A", T["primary"], 160, open_, PROJECTS)
    return out

# ================================================================ 화면 조합
SERVICE = "프로젝트 관리"
MENU = ["대시보드", "프로젝트 관리", "간트차트", "칸반보드", "문서", "에이전트"]
ADMIN_MENU = ["권한 관리", "MCP 연결", "LLM 설정"]
COL = [T["primary"], T["green"], T["orange"], T["purple"]]

def agent_rail():
    """접힌 에이전트 사이드 (관리 화면용) · 펼치면 agent_panel"""
    return ([rect(944, 57, 56, 563, T["surface"]), rect(944, 57, 1, 563, T["border"])] + agent_icon(972, 92, 15) +
            [f'<path d="M976 130 l-6 6 6 6" stroke="{T["muted"]}" stroke-width="2" fill="none" stroke-linecap="round"/>',
             f'<text x="972" y="166" font-family="{FONT}" font-size="13" font-weight="700" fill="{T["muted"]}" '
             f'text-anchor="start" writing-mode="tb">에이전트</text>'])

def frame(active, title, agent=True, rail=False):
    """공통 틀 · agent=True면 우측 에이전트 사이드 · rail=True면 접힌 사이드"""
    s = [rect(0, 0, 1000, 620, T["bg"])] + header(title=SERVICE)
    s += [text(204, 96, title, 22, 900)]
    if rail:
        s += agent_rail()
    elif agent:
        s += agent_panel(760, 56, 240, 564)
    return s + pm_sidebar(active)

def fit(elements, scale=.93):
    """관리 화면 본문을 접힌 사이드 폭만큼 줄이기"""
    return [f'<g transform="translate(204 112) scale({scale}) translate(-204 -112)">'] + elements + ["</g>"]

def page_login():
    s = [rect(0, 0, 1000, 620, "url(#loginbg)"), f'<circle cx="120" cy="520" r="160" fill="{T["primary"]}" opacity=".06"/>',
         f'<circle cx="900" cy="90" r="140" fill="{T["purple"]}" opacity=".07"/>']
    x, y = 330, 80
    s += [card(x, y, 340, 460, 20)] + logo(x + 146, y + 32, 48)
    s += [text(x + 170, y + 112, SERVICE, 24, 900, T["text"], "middle")]
    s += input_field(x + 40, y + 136, "아이디", 260) + input_field(x + 40, y + 214, "비밀번호", 260, 8)
    s += button(x + 40, y + 304, "로그인", 260)
    s += [f'<rect x="{x + 76}" y="{y + 378}" width="12" height="10" rx="2" fill="{T["muted"]}"/>',
          f'<path d="M{x + 78} {y + 378} v-3 a4 4 0 0 1 8 0 v3" stroke="{T["muted"]}" stroke-width="2" fill="none"/>',
          text(x + 96, y + 388, "비밀번호는 암호화되어 저장", 12, 500, T["muted"])]
    s += [skel(x + 110, y + 420, 120, 8)]
    return s

def page_dashboard():
    s = frame("대시보드", "전체 진행사항")
    for i, c in enumerate([T["primary"], T["green"], T["orange"]]):
        s += stat_tile(204 + i * 182, 118, c, 168, 96)
    s += [card(204, 230, 536, 200, 16), text(224, 260, "프로젝트별 진행률", 15, 900)]
    for i, (nm, v) in enumerate([("프로젝트 A", .72), ("프로젝트 B", .45), ("프로젝트 C", .88), ("프로젝트 D", .2)]):
        y = 290 + i * 34
        s += [text(224, y + 9, nm, 13, 700)] + progress_bar(320, y, 340, v, COL[i]) + [text(720, y + 10, f"{int(v * 100)}%", 13, 900, COL[i], "end")]
    s += [card(204, 444, 536, 152, 16), text(224, 472, "최근 Task", 15, 900)]
    for i, (st, c) in enumerate([("NEW", T["purple"]), ("진행", T["primary"]), ("완료", T["green"])]):
        y = 492 + i * 32
        b, _ = badge(224, y, st, c)
        s += b + [skel(300, y + 8, 220 - i * 30, 9), skel(640, y + 8, 80, 8, T["skeleton_light"])]
    return s

def page_projects():
    s = frame("프로젝트 관리", "프로젝트 관리")
    s += button(620, 74, "+ 새 프로젝트", 120)
    data = [("프로젝트 A", .72, T["primary"], "진행"), ("프로젝트 B", .45, T["orange"], "진행"), ("프로젝트 C", .88, T["green"], "검토")]
    for i, (nm, v, c, st) in enumerate(data):
        s += project_card(204 + (i % 2) * 274, 130 + (i // 2) * 214, nm, v, c, st, 262, 198)
    x, y = 204 + 274, 344
    s += [f'<rect x="{x}" y="{y}" width="262" height="198" rx="16" fill="none" stroke="#C9D3E1" stroke-width="2" stroke-dasharray="8 6"/>',
          text(x + 131, y + 106, "+ 새 프로젝트", 16, 700, T["muted"], "middle")]
    s += project_select(10, 94, "프로젝트 A", T["primary"], 160, True, PROJECTS)   # 펼친 드롭다운은 맨 마지막에 (가장 위)
    return s

def proj_head(title):
    return [text(204, 96, title, 22, 900)]

def page_gantt():
    s = frame("간트차트", "간트차트")
    rows = [("요구사항 정리", 0, 3, T["green"], 1), ("화면 설계", 2, 4, T["green"], 1), ("DB 설계", 4, 3, T["primary"], .7),
            ("백엔드 API", 6, 5, T["primary"], .3), ("MCP 서버", 8, 4, T["purple"], .1), ("프론트엔드", 7, 6, T["orange"], .2), ("테스트", 12, 2, T["muted"], 0)]
    s += gantt_chart(204, 124, 536, 472, rows)
    return s

def page_kanban():
    s = frame("칸반보드", "칸반보드")
    cols = [("대기", T["orange"], 2, "로그인 API"), ("진행", T["primary"], 3, None), ("검토", T["purple"], 1, None), ("완료", T["green"], 2, None)]
    for i, (nm, c, n, nt) in enumerate(cols):
        s += kanban_column(204 + i * 136, 124, nm, c, n, 128, 472, nt)
    return s

def page_docs():
    s = frame("문서", "문서")
    s += [card(204, 124, 170, 472, 16)]
    s += doc_tree(216, 144, [("기획", ["요구사항.md", "화면정의.md"]), ("설계", ["아키텍처.md", "API.md", "DB.md"])], "API.md", 150)
    s += [rect(216, 540, 146, 36, T["field"], 10), text(232, 563, "문서 검색", 13, 500, T["muted"])]
    s += md_viewer(386, 124, 354, 472, "API 설계", "docs/설계/API.md")
    return s

def approval_card(x, y, w=420, state="pending"):
    """Agent가 만든 Task 승인 요청 카드 · state = pending | approved | canceled"""
    h = 196
    out = [card(x, y, w, h, 14), rect(x, y, 6, h, T["purple"], 3),
           rect(x + 24, y + 18, 92, 22, T["purple"], 11, ' opacity=".15"'), text(x + 70, y + 34, "Task 등록 요청", 12, 700, T["purple"], "middle"),
           text(x + 24, y + 70, "로그인 API 개발", 18, 900)]
    for k, (lb, v) in enumerate([("프로젝트", "프로젝트 A"), ("상태", "대기"), ("마감", "금요일")]):
        out += [text(x + 24, y + 100 + k * 24, lb, 13, 700, T["muted"]), text(x + 100, y + 100 + k * 24, v, 13, 700)]
    if state == "pending":
        out += button(x + w - 236, y + h - 60, "취소", 100, "outline") + button(x + w - 124, y + h - 60, "승인", 100)
    elif state == "approved":
        out += [rect(x + w - 150, y + h - 54, 126, 32, T["green"], 16, ' opacity=".15"'),
                f'<path d="M{x + w - 134} {y + h - 38} l4 4 8 -8" stroke="{T["green"]}" stroke-width="2.5" fill="none" stroke-linecap="round"/>',
                text(x + w - 112, y + h - 33, "승인 · 등록됨", 13, 700, T["green"])]
    else:
        out += [rect(x + w - 120, y + h - 54, 96, 32, T["muted"], 16, ' opacity=".15"'), text(x + w - 72, y + h - 33, "취소됨", 13, 700, T["muted"], "middle")]
    return out

def page_agent():
    s = [rect(0, 0, 1000, 620, T["bg"])] + header(title=SERVICE) + pm_sidebar("에이전트")
    s += agent_icon(220, 92, 16) + [text(246, 99, "에이전트", 20, 900)] + status_dot(340, 93, "LLM 연결됨")
    s += text_bubble(560, 126, ["프로젝트 A에 '로그인 API 개발' Task", "등록해줘. 마감은 금요일"], "user", 400)
    s += text_bubble(204, 200, ["아래 내용으로 Task를 등록할까요?"], "agent", 300)
    s += approval_card(204, 252, 440, "pending")
    s += [text(668, 264, "승인 후", 13, 700, T["muted"])]
    # 승인 후 상태 미리보기 (작게)
    s += [f'<g transform="translate(668 274) scale(.68) translate(-668 -274)">'] + approval_card(668, 274, 440, "approved") + ["</g>"]
    s += [text(668, 420, "취소 시", 13, 700, T["muted"])]
    s += [f'<g transform="translate(668 430) scale(.6) translate(-668 -430)">'] + approval_card(668, 430, 440, "canceled") + ["</g>"]
    s += message_input(204, 560, 776)
    return s

def page_mcp():
    s = frame("MCP 연결", "MCP 연결", rail=True)
    b = []
    b += [card(204, 124, 380, 140, 16), text(224, 154, "MCP 서버", 15, 900)] + status_dot(500, 149, "실행 중")
    b += text_field(224, 168, "주소", "http://localhost:8000/mcp", 340, True)
    b += [card(204, 280, 380, 316, 16), text(224, 310, "제공 Tool", 15, 900)]
    tools = [("search_docs", "기획/설계 문서 검색"), ("list_projects", "프로젝트 목록"), ("get_new_tasks", "새로 올라온 Task 읽기"),
             ("create_task", "Task 등록"), ("update_task", "Task 상태 변경")]
    for i, (n, dsc) in enumerate(tools):
        y = 336 + i * 50
        b += [rect(224, y, 340, 40, T["field"], 10), mono(240, y + 25, n, 13, T["primary"], 700), text(548, y + 25, dsc, 12, 500, T["muted"], "end")]
    b += code_block(600, 124, 380, [("{", "#C9D3E1"), ('  "mcpServers": {', "#C9D3E1"), ('    "pm": {', "#7CC8F5"),
                                    ('      "url": "http://localhost:8000/mcp"', "#63E6BE"), ("    }", "#7CC8F5"), ("  }", "#C9D3E1"), ("}", "#C9D3E1")],
                    "Claude · GPT 등 PC Agent 연결 설정")
    b += [card(600, 386, 380, 210, 16), text(620, 416, "연결된 Agent", 15, 900)]
    for i, (nm, c) in enumerate([("Claude Desktop", T["orange"]), ("ChatGPT", T["green"]), ("시스템 내 Agent", T["purple"])]):
        y = 440 + i * 46
        b += [f'<circle cx="636" cy="{y + 14}" r="14" fill="{c}" opacity=".18"/>', f'<circle cx="636" cy="{y + 14}" r="5" fill="{c}"/>',
              text(660, y + 19, nm, 14, 700)] + status_dot(900, y + 14, "연결")
    s += fit(b)
    return s

def page_llm():
    s = frame("LLM 설정", "LLM 설정", rail=True)
    b = []
    b += [card(204, 124, 480, 472, 16), text(224, 156, "Agent가 사용할 LLM", 15, 900)]
    b += select(224, 176, "Provider", "OpenRouter", 440)
    b += select(224, 254, "모델", "openai/gpt-5.4-nano", 440, True)
    b += text_field(224, 332, "Base URL", "https://openrouter.ai/api/v1", 440, True)
    b += input_field(224, 410, "API Key", 440, 14)
    b += slider(224, 490, "Temperature", .3, 440)
    b += button(544, 540, "저장", 120)
    b += [card(700, 124, 280, 230, 16), text(720, 156, "저장 위치", 15, 900)]
    b += [f'<path d="M760 192 v40 a40 12 0 0 0 80 0 v-40" fill="{T["primary"]}" opacity=".12" stroke="{T["primary"]}" stroke-width="2"/>',
          f'<ellipse cx="800" cy="192" rx="40" ry="12" fill="#FFFFFF" stroke="{T["primary"]}" stroke-width="2"/>',
          mono(800, 274, "llm_settings", 14, T["primary"], 700, "middle"), text(800, 300, "DB 테이블에 저장", 13, 500, T["muted"], "middle"),
          text(800, 324, "Agent가 이 설정으로 동작", 13, 500, T["muted"], "middle")]
    b += [card(700, 370, 280, 226, 16), text(720, 402, "옵션", 15, 900)]
    for i, (nm, on) in enumerate([("Agent에서 사용", True), ("Tool 호출 허용", True), ("대화 기록 저장", False)]):
        y = 430 + i * 50
        b += [text(720, y + 17, nm, 14, 500)] + toggle(918, y, on)
    s += fit(b)
    return s

def page_perm():
    s = frame("권한 관리", "권한 관리", rail=True)
    b = button(820, 74, "+ 사용자 초대", 124)
    b += [card(204, 124, 740, 472, 16), rect(204, 124, 740, 44, "#F7F9FC", 16), rect(204, 154, 740, 14, "#F7F9FC")]
    for j, h in enumerate(["사용자", "역할", "프로젝트 A", "프로젝트 B", "프로젝트 C"]):
        b.append(text([228, 420, 580, 700, 820][j], 152, h, 13, 700, T["muted"], "start" if j < 2 else "middle"))
    users = [("관리자", T["red"], [1, 1, 1]), ("매니저", T["purple"], [1, 1, 0]), ("멤버", T["primary"], [1, 0, 1]),
             ("멤버", T["primary"], [0, 1, 0]), ("뷰어", T["muted"], [1, 0, 0])]
    for i, (role, c, acc) in enumerate(users):
        y = 200 + i * 74
        b += avatar_group(240, y + 10, 1, 16) + [skel(266, y + 2, 90, 10), skel(266, y + 20, 120, 8, T["skeleton_light"])]
        bb, _ = badge(420, y - 2, role, c)
        b += bb
        for k, v in enumerate(acc):
            cx = [580, 700, 820][k]
            if v:
                b += [rect(cx - 11, y - 1, 22, 22, T["primary"], 6),
                      f'<path d="M{cx - 6} {y + 10} l4 4 8 -8" stroke="#FFFFFF" stroke-width="2.5" fill="none" stroke-linecap="round"/>']
            else:
                b += [f'<rect x="{cx - 11}" y="{y - 1}" width="22" height="22" rx="6" fill="none" stroke="#C9D3E1" stroke-width="2"/>']
        if i < 4:
            b.append(rect(224, y + 44, 700, 1, T["skeleton_light"]))
    return s + fit(b)

PAGES = [
    ("pm-login", "로그인", page_login, "login_card 구성(logo · input_field · button)"),
    ("pm-dashboard", "대시보드 · 전체 진행사항", page_dashboard, "header · project_select · stat_tile · progress_bar · badge · agent_panel"),
    ("pm-projects", "프로젝트 관리 · 드롭다운으로 프로젝트 선택", page_projects, "project_select(펼침) · project_card · progress_bar · agent_panel"),
    ("pm-gantt", "간트차트", page_gantt, "project_select · gantt_chart · agent_panel"),
    ("pm-kanban", "칸반보드", page_kanban, "project_select · kanban_column · task_card(NEW · Agent) · agent_panel"),
    ("pm-docs", "문서 (md viewer)", page_docs, "project_select · doc_tree · md_viewer · agent_panel"),
    ("pm-perm", "권한 관리", page_perm, "badge · avatar_group · button · agent_rail(접힌 에이전트)"),
    ("pm-agent", "에이전트로 Task 등록 · 승인 / 취소", page_agent, "text_bubble · approval_card(승인 / 취소) · message_input · status_dot"),
    ("pm-mcp", "MCP 연결", page_mcp, "text_field · code_block · status_dot · agent_rail"),
    ("pm-llm", "LLM 설정", page_llm, "select · text_field · input_field · slider · toggle · agent_rail"),
]
PAGE_DEFS = ["primary", "agent", "shadow", "loginbg"]

def page_svgs():
    return [(pid, title, svg(1000, 620, fn(), PAGE_DEFS), used) for pid, title, fn, used in PAGES]

def new_components():
    """README에 추가할 컴포넌트 (id, 제목, 설명, 사용법, svg)"""
    gantt_rows = [("요구사항 정리", 0, 3, T["green"], 1), ("DB 설계", 2, 4, T["primary"], .6), ("백엔드 API", 5, 6, T["purple"], .2)]
    return [
        ("project-select", "프로젝트 드롭다운 (Project Select)", "좌측 메뉴 상단 · 현재 프로젝트 표시 · 펼치면 프로젝트 목록 + 새 프로젝트",
         "`project_select(x, y, name, color, w=160, open_=False, items=())`",
         svg(420, 270, project_select(6, 6, "프로젝트 A", T["primary"]) + project_select(216, 6, "프로젝트 A", T["primary"], 160, True, PROJECTS), ["shadow"])),
        ("approval-card", "승인 카드 (Approval Card)", "Agent가 만든 Task를 사람이 승인 / 취소 · 상태별 표시(대기 · 승인 · 취소)",
         "`approval_card(x, y, w=420, state='pending' | 'approved' | 'canceled')`",
         svg(900, 210, approval_card(6, 6, 440, "pending") + approval_card(456, 6, 440, "approved"), ["primary", "shadow"], T["bg"])),
        ("tabs", "탭 (Tabs)", "페이지 안 보기 전환 · 현재 탭 강조", "`tabs(x, y, items, active)`",
         svg(380, 38, tabs(0, 0, ["개요", "간트차트", "칸반보드", "문서"], "간트차트"), ["shadow"])),
        ("select", "선택 상자 (Select)", "라벨 + 값 + ▾", "`select(x, y, label, value, w=280, value_mono=False)`",
         svg(300, 66, select(0, 0, "Provider", "OpenRouter"))),
        ("slider", "슬라이더 (Slider)", "라벨 + 값 + 막대", "`slider(x, y, label, value, w=280, shown='0.3')`",
         svg(300, 50, slider(0, 0, "Temperature", .3))),
        ("project-card", "프로젝트 카드 (Project Card)", "이름 · 상태 · 진행률 · 참여자", "`project_card(x, y, name, value, color, status)`",
         svg(580, 210, project_card(10, 6, "프로젝트 A", .72, T["primary"], "진행") + project_card(298, 6, "프로젝트 B", .45, T["orange"], "대기"), ["shadow"], T["bg"])),
        ("gantt-chart", "간트차트 (Gantt Chart)", "작업별 기간 막대 · 진행률 채움 · 오늘 표시선 · 주말 음영",
         "`gantt_chart(x, y, w, h, rows, days=14, today=6)` · rows = (이름, 시작일, 기간, 색, 진행률)",
         svg(720, 220, gantt_chart(10, 6, 700, 206, gantt_rows), ["shadow"], T["bg"])),
        ("kanban-column", "칸반 열 (Kanban Column)", "열 제목 · 개수 · 작업 카드 · Agent가 등록한 새 Task 강조",
         "`kanban_column(x, y, title, color, n, w=190, h=470, new_title=None)`",
         svg(420, 380, kanban_column(10, 6, "대기", T["orange"], 2, 190, 366, "로그인 API 개발") + kanban_column(216, 6, "진행", T["primary"], 3, 190, 366), ["shadow"], T["bg"])),
        ("doc-tree", "문서 트리 (Doc Tree)", "폴더 · md 파일 목록 · 현재 문서 강조", "`doc_tree(x, y, groups, active, w=210)`",
         svg(220, 240, doc_tree(6, 6, [("기획", ["요구사항.md", "화면정의.md"]), ("설계", ["아키텍처.md", "API.md"])], "API.md"))),
        ("md-viewer", "마크다운 뷰어 (Md Viewer)", "md 렌더링 화면 · 제목 · 목록 · 코드 블록 · 표", "`md_viewer(x, y, w, h, title, path)`",
         svg(560, 490, md_viewer(10, 6, 540, 476, "API 설계", "docs/설계/API.md"), ["shadow"], T["bg"])),
        ("code-block", "코드 블록 (Code Block)", "다크 배경 · 고정폭 글꼴 · 줄별 색", "`code_block(x, y, w, lines, title=None)`",
         svg(380, 140, code_block(0, 0, 380, [('{ "mcpServers": {', "#C9D3E1"), ('    "pm": { "url": "http://localhost:8000/mcp" }', "#63E6BE"), ("} }", "#C9D3E1")], "연결 설정"))),
        ("text-bubble", "글자 말풍선 (Text Bubble)", "실제 문장이 들어간 채팅 말풍선", "`text_bubble(x, y, lines, who='agent' | 'user', w=300)`",
         svg(420, 130, text_bubble(100, 0, ["Task 등록해줘"], "user", 220) + text_bubble(0, 62, ["Task를 등록했어요.", "칸반보드에서 확인하세요."], "agent", 300), ["primary"])),
    ]
