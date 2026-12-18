// 대회 LLM 프록시 (Cloudflare Worker)
// 참가자 Agent → [이 Worker: 길이·토큰 제한, 팀 토큰 검사] → AI Gateway → DeepSeek
//
// 왜 필요한가
//  - AI Gateway 에는 "요청 1건의 길이" 를 막는 설정이 없다 (요청 수 · 지출 한도만 있음)
//  - 참가자는 이 Worker 주소만 알기 때문에 코드를 바꿔도 제한을 우회할 수 없다
//  - 진짜 LLM API 키는 Worker 시크릿에만 있고, 참가자에게는 팀 토큰만 준다
//
// 배포 (wrangler)
//   wrangler secret put LLM_API_KEY      # AI Gateway 호출용 진짜 키
//   wrangler secret put TEAM_TOKENS      # 팀 토큰 목록, 쉼표로 구분  예) team-a-xxx,team-b-yyy
//   vars: ACCOUNT_ID, GATEWAY_ID(my-tencent), PROVIDER(custom-tencent)  (선택: MAX_* 제한값)
//
// 참가자 쪽: LLM_BASE_URL=https://<worker>.workers.dev  /  LLM_API_KEY=<팀 토큰>

const DEFAULTS = {
  MAX_MESSAGES: 40, // messages 배열 최대 개수
  MAX_CHARS: 32000, // 모든 메시지 본문 합계 (글자 수)
  MAX_TOKENS: 2000, // 응답 토큰 상한 (넘기면 이 값으로 낮춤)
  DEFAULT_MAX_TOKENS: 1000, // 안 보냈을 때 넣어 줄 값
  ALLOWED_MODELS: "deepseek-v4.1-flash-1214",
};

const json = (status, message) =>
  new Response(JSON.stringify({ error: { message } }), {
    status,
    headers: { "content-type": "application/json; charset=utf-8" },
  });

// 메시지 하나의 글자 수: 본문 + 도구 호출 인자
function sizeOf(m) {
  let n = 0;
  if (typeof m.content === "string") n += m.content.length;
  else if (Array.isArray(m.content)) for (const p of m.content) n += (p.text || "").length;
  if (Array.isArray(m.tool_calls)) n += JSON.stringify(m.tool_calls).length;
  return n;
}

export default {
  async fetch(request, env) {
    const cfg = { ...DEFAULTS, ...env };
    const maxMessages = Number(cfg.MAX_MESSAGES);
    const maxChars = Number(cfg.MAX_CHARS);
    const maxTokens = Number(cfg.MAX_TOKENS);
    const allowed = String(cfg.ALLOWED_MODELS).split(",").map((s) => s.trim());

    const url = new URL(request.url);
    if (request.method !== "POST" || !url.pathname.endsWith("/chat/completions"))
      return json(404, "POST /chat/completions 만 지원합니다");

    // 1) 팀 토큰 검사
    const token = (request.headers.get("authorization") || "").replace(/^Bearer\s+/i, "");
    const teams = String(env.TEAM_TOKENS || "").split(",").map((s) => s.trim()).filter(Boolean);
    if (!token || (teams.length && !teams.includes(token))) return json(401, "팀 토큰이 올바르지 않습니다");

    // 2) 본문 검사
    let body;
    try {
      body = await request.json();
    } catch {
      return json(400, "JSON 본문이 필요합니다");
    }
    if (!Array.isArray(body.messages) || body.messages.length === 0)
      return json(400, "messages 배열이 필요합니다");
    if (!allowed.includes(body.model)) return json(400, `허용된 모델만 사용할 수 있습니다: ${allowed.join(", ")}`);
    if (body.messages.length > maxMessages)
      return json(413, `messages ${body.messages.length}개 > 최대 ${maxMessages}개 (오래된 대화를 요약하세요)`);
    const chars = body.messages.reduce((sum, m) => sum + sizeOf(m), 0);
    if (chars > maxChars) return json(413, `입력 ${chars}자 > 최대 ${maxChars}자 (대화를 줄이세요)`);

    // 3) 응답 길이는 거절하지 않고 상한으로 낮춘다
    const asked = body.max_completion_tokens ?? body.max_tokens ?? Number(cfg.DEFAULT_MAX_TOKENS);
    body.max_tokens = Math.min(Number(asked), maxTokens);
    delete body.max_completion_tokens;
    body.n = 1;

    // 4) 진짜 키로 AI Gateway 호출
    const upstream = `https://gateway.ai.cloudflare.com/v1/${env.ACCOUNT_ID}/${env.GATEWAY_ID}/${env.PROVIDER}/chat/completions`;
    return fetch(upstream, {
      method: "POST",
      headers: { "content-type": "application/json", authorization: `Bearer ${env.LLM_API_KEY}` },
      body: JSON.stringify(body),
    });
  },
};
