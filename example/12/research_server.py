"""조사 Agent (A2A 서버, http://localhost:9001) · data 폴더의 자료만 읽고 정리"""
from pathlib import Path

import uvicorn
from a2a.types import AgentSkill
from langchain.tools import tool

from a2a_common import build_agent, build_app, build_card

PORT = 9001
DATA = Path(__file__).parent / "data"


@tool
def list_files() -> list[str]:
    """읽을 수 있는 자료 파일 이름 목록을 돌려준다."""
    return sorted(p.name for p in DATA.glob("*.md"))


@tool
def read_file(name: str) -> str:
    """자료 파일 하나를 읽는다. name은 list_files가 돌려준 파일 이름."""
    if name not in {p.name for p in DATA.glob("*.md")}:
        return f"없는 파일: {name}"
    return (DATA / name).read_text(encoding="utf-8")


agent = build_agent(
    "너는 조사 Agent다. 먼저 list_files로 자료를 확인하고 read_file로 모두 읽은 뒤 답한다. "
    "자료에 있는 내용만 쓰고 추측하지 않는다. 아래 형식으로만 답한다.\n"
    "## 확인한 사실\n- 사실 (출처: 파일 이름)\n"
    "## 확인하지 못한 것\n- 자료에 없어서 답할 수 없는 내용",
    tools=[list_files, read_file],
)

card = build_card(
    name="Research Agent",
    description="조사 Agent · 자료를 읽고 사실과 출처를 정리",
    skill=AgentSkill(id="research", name="자료 조사", description="주제를 받으면 자료를 읽고 사실 · 출처 · 확인하지 못한 것을 정리",
                     tags=["조사"], examples=["FDE가 하는 일을 조사해줘"]),
    port=PORT,
)

if __name__ == "__main__":
    uvicorn.run(build_app(agent, card), host="127.0.0.1", port=PORT)
