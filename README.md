# FDE 특강 3강 Part 1 — FDE와 AX

## 슬라이드
- 21기 1주차 (Agent 활용과 A2A · 236장): https://escon1004.github.io/fde-lecture/slides/new/
- 파이널 프로젝트 (기업 선정부터 제안 설계까지 · 61장): https://escon1004.github.io/fde-lecture/slides/proposal/
- 방향키(← →) 또는 스페이스로 넘기기 · `f` 전체화면 · URL 끝 `#번호`로 해당 장 바로 열기

### 지난 강의 (slides/old/)
- 3강: https://escon1004.github.io/fde-lecture/slides/old/3/
- 4강 (새 버전 · 139장): https://escon1004.github.io/fde-lecture/slides/old/4/
- 4강 보강 (17기 사례 AXcellent · 87장): https://escon1004.github.io/fde-lecture/slides/old/4-boost/
  - 시연 영상(21 · 38 · 39장)은 화면을 클릭하면 재생
- 5강 (대회 · 164장): https://escon1004.github.io/fde-lecture/slides/old/5/
- 5강 보강 (Agentic 설계와 평가 · 27장): https://escon1004.github.io/fde-lecture/slides/old/5-boost/

## 실습 (lecture/)
- `lecture/01. llama-3.2-3b-kullm-finetuning.ipynb` — 실습 01: LLM 파인튜닝 맛보기
- Colab에서 열고 **파일 → Drive에 사본 저장** 후 진행
- `lecture/03_lora_matrix.ipynb` — 실습 02: LoRA 행렬 이해하기
- `lecture/02_vector_embedding_cosine_similarity.ipynb` — 실습 03: 벡터 임베딩과 코사인 유사도 (OpenRouter 키는 Colab 보안 비밀 `OPENROUTER_KEY`에 직접 등록)
- `lecture/04_langchain_create_agent.ipynb` — LangChain `create_agent`로 툴 2개(날씨 · 계산기)를 쓰는 LLM Agent 예제 (OpenRouter 키 필요)

## 예제 (example/)
- `example/05/` — 실습 05: MCP 서버를 로컬 HTTP로 띄우고 LangChain Agent로 연결 (Tavily API 웹 검색 툴 포함, 키는 `.env`)
