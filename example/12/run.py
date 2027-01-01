"""주제 → 조사 Agent → 보고서 Agent → report.md (A2A 클라이언트)"""
import asyncio
import sys
import uuid
from pathlib import Path

import httpx
from a2a.client import A2ACardResolver, ClientConfig, create_client
from a2a.helpers import get_stream_response_text, new_text_message
from a2a.types import Role, SendMessageRequest

sys.stdout.reconfigure(encoding="utf-8")
RESEARCH_URL = "http://localhost:9001"
REPORT_URL = "http://localhost:9002"
TOPIC = " ".join(sys.argv[1:]) or "FDE는 어떤 일을 하고, 국내 기업은 어떤 사람을 뽑는가"


async def connect(http, url):
    """Agent Card 읽기 → 카드 정보로 A2A 클라이언트 만들기"""
    card = await A2ACardResolver(http, url).get_agent_card()
    print(f"[카드] {card.name} · {card.description}")
    return await create_client(card, client_config=ClientConfig(streaming=False, httpx_client=http))


async def ask(client, text: str) -> str:
    msg = new_text_message(text, context_id=str(uuid.uuid4()), role=Role.ROLE_USER)
    answer = ""
    async for resp in client.send_message(SendMessageRequest(message=msg)):
        answer += get_stream_response_text(resp)
    return answer


async def main():
    async with httpx.AsyncClient(timeout=180) as http:
        researcher = await connect(http, RESEARCH_URL)
        reporter = await connect(http, REPORT_URL)

        findings = await ask(researcher, f"주제: {TOPIC}\n자료를 조사해서 정해진 형식으로 정리해줘.")
        print(f"\n[조사 → 보고서]\n{findings}\n")
        if "출처" not in findings:                 # 넘기기 전에 형식 확인
            sys.exit("조사 결과에 출처가 없어 중단")

        report = await ask(reporter, f"주제: {TOPIC}\n\n아래 조사 결과로 보고서를 써줘.\n\n{findings}")
        Path("report.md").write_text(report, encoding="utf-8")
        print(f"[완료] report.md 저장 · {len(report)}자")


if __name__ == "__main__":
    asyncio.run(main())
