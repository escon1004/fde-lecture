"""보고서 Agent (A2A 서버, http://localhost:9002) · 받은 조사 결과로만 보고서 작성"""
import uvicorn
from a2a.types import AgentSkill

from a2a_common import build_agent, build_app, build_card

PORT = 9002

agent = build_agent(
    "너는 보고서 Agent다. 전달받은 조사 결과만 사용해 한국어 보고서를 마크다운으로 쓴다. "
    "새로운 사실을 더하지 않고, 문장마다 출처 파일 이름을 남긴다. "
    "순서: 제목 → 요약 3줄 → 본문 → 확인하지 못한 것. 보고서 본문만 출력한다."
)

card = build_card(
    name="Report Agent",
    description="보고서 Agent · 조사 결과를 읽기 쉬운 보고서로 작성",
    skill=AgentSkill(id="report", name="보고서 작성", description="조사 결과를 받아 제목 · 요약 · 본문 · 확인하지 못한 것으로 정리",
                     tags=["보고서"], examples=["이 조사 결과로 보고서를 써줘"]),
    port=PORT,
)

if __name__ == "__main__":
    uvicorn.run(build_app(agent, card), host="127.0.0.1", port=PORT)
