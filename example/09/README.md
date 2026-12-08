# 4강 실습 05~07 · CI/CD · GitHub Actions로 테스트 · 배포 자동화

3강 실습 06 프로젝트 관리 서비스의 **Task API 일부(목록 · 생성 · 완료)** 를 작은 FastAPI 서버로 떼어 내고,
GitHub Actions로 **push 때 테스트(CI)** · **main 에 올리면 테스트 통과 후 서버 배포(CD)** 를 자동화하는 예제입니다.

```
[개발자 PC]  git push
     │
     ▼
[GitHub Actions]
  ci.yml      브랜치 push · Pull Request  →  pytest
  deploy.yml  main push  →  pytest 통과  →  이미지 빌드 → scp → ssh
     │                                                        │
     ▼                                                        ▼
  실패하면 여기서 멈춤 (배포 안 함)                 [리눅스 서버 /opt/taskapi]
                                                    docker load → docker compose up
                                                    http://서버:8000/api/health
```

- LLM 키 필요 없음
- 배포 방식: Actions에서 이미지 빌드 → `docker save` → 서버로 복사 → `docker load` → `docker compose up` (서버는 빌드하지 않음)

## 4강 실습 구성

| 4강 실습 | 내용 | 이 문서 |
|---|---|---|
| 05 · CI | 로컬 테스트 → 내 저장소로 push → 브랜치 push 때 ci 실행 → 일부러 실패 · 고치기 | 1 ~ 5 |
| 06 · CD | 서버 준비 → 배포용 SSH 키 → Secrets 등록 → main merge 때 자동 배포 | 6 ~ 8 |
| 07 · Agent | Claude Code에게 workflow 작성 · 실패 로그 분석 맡기기 | 9 |

## 파일

| 파일 | 역할 |
|---|---|
| `app/main.py` | Task API · `GET /api/tasks` · `POST /api/tasks` · `PATCH /api/tasks/{id}` · `GET /api/health` |
| `tests/test_tasks.py` | 테스트 7개 (CI에서 실행) |
| `tests/test_fail_demo.py` | 일부러 실패하는 테스트 · `FAIL_DEMO=1` 일 때만 실행 |
| `Dockerfile` · `docker-compose.yml` | 컨테이너 이미지 · 실행 설정 |
| `.github/workflows/ci.yml` | CI · 브랜치 push · Pull Request 때 pytest |
| `.github/workflows/deploy.yml` | CD · main push → 테스트 → SSH 배포 → 헬스 체크 |
| `scripts/server_setup.sh` | 서버 최초 준비 (Docker 설치 · 배포 폴더 · 선택: 저장소 클론) |
| `scripts/remote_deploy.sh` | 서버에서 실행되는 배포 스크립트 (deploy.yml 이 ssh 로 실행) |
| `AGENT_PROMPTS.md` | Claude Code에게 workflow 작성 · 실패 로그 분석을 맡길 때 쓰는 프롬프트 예시 |
| `setup.ps1` / `setup.sh` | 가상환경(venv) 생성 + 패키지 설치 + `.env` 생성 |

## 1. 받기 · 설치

```bash
git clone https://github.com/escon1004/fde-lecture.git
cd fde-lecture/example/09
```

**Windows (PowerShell)**

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass   # 스크립트 실행이 막혀 있을 때만
.\setup.ps1
```

**macOS / Linux**

```bash
bash setup.sh
```

## 2. 로컬에서 테스트 · 실행

가상환경 활성화

```powershell
.\.venv\Scripts\Activate.ps1      # Windows
```

```bash
source .venv/bin/activate         # macOS / Linux
```

테스트

```bash
pytest -v
```

→ `7 passed, 1 skipped` 이면 성공 (skip 1개 = 실패 실습용 테스트)

- LLM 키 불필요 · `.env` 수정 없음
- Windows 터미널에서 한글이 깨지면: `$env:PYTHONUTF8="1"`

서버 실행

```bash
uvicorn app.main:app --reload
```

→ http://localhost:8000/docs 에서 API 직접 호출

Docker로 실행 (Docker Desktop 필요)

```bash
docker compose up -d --build
curl http://localhost:8000/api/health
docker compose down
```

## 3. 실습 05 · 내 GitHub 저장소 만들고 push

- GitHub 웹 → 오른쪽 위 + → New repository → 이름 `taskapi` · README · .gitignore 추가 없이 **빈 저장소**로 생성
- GitHub Actions는 **저장소 최상위의 `.github/workflows`** 만 읽음
- 이 폴더(`example/09`)의 내용을 새 저장소의 **최상위**로 복사해서 사용

```bash
# example/09 폴더 안에서
git init -b main
git add .
git status                  # .env · .venv 가 없는지 확인
git commit -m "task api + ci/cd"
git remote add origin https://github.com/<내 계정>/taskapi.git
git push -u origin main
```

- `.env` · `.venv` 는 `.gitignore` 로 제외됨
- 첫 push 때 deploy.yml 이 실행되지만 Secrets 가 없어서 배포 단계는 실패 → 실습 06(6 ~ 8)에서 해결

## 4. 실습 05 · 브랜치 push → ci 실행 확인

```bash
git switch -c feature/ci-test
git commit --allow-empty -m "ci 실행 확인"
git push -u origin feature/ci-test
```

- Actions 탭: 브랜치 push → **ci** · test 초록 체크
- Pull Request를 만들면 PR 화면에 테스트 결과 표시

## 5. 실습 05 · 일부러 실패시키기 → 고치기

시나리오: "Task 이름은 50자까지" 규칙이 새로 생겼는데 테스트만 먼저 추가된 상황 (`tests/test_fail_demo.py`)

**로컬에서 먼저 실패 보기**

```bash
FAIL_DEMO=1 pytest -v                      # macOS / Linux
```

```powershell
$env:FAIL_DEMO="1"; pytest -v; Remove-Item Env:FAIL_DEMO    # Windows
```

```
FAILED tests/test_fail_demo.py::test_title_max_length - assert 201 == 422
========================= 1 failed, 7 passed =========================
```

**GitHub에서 빨간 X 만들기**

1. Settings → Secrets and variables → Actions → **Variables** 탭 → `FAIL_DEMO` = `1`
2. 브랜치에 다시 push

```bash
git commit --allow-empty -m "fail demo"
git push
```

3. Actions → **ci 빨간 X** → Test 단계 로그 확인

**고치고 다시 push**

1. `app/main.py` 의 `title: str = Field(min_length=1)` → `Field(min_length=1, max_length=50)`
2. 로컬 확인: `FAIL_DEMO=1 pytest -v` → 8개 모두 통과
3. push → ci 다시 실행 → 초록 체크

```bash
git commit -am "Task 이름 50자 제한"
git push
```

4. 끝나면 Variables 의 `FAIL_DEMO` 삭제

다른 방법: `app/main.py` 에 버그를 직접 넣기 (예: 완료 시 `progress = 1` 을 `0.5` 로) → `test_complete_task` 실패

## 6. 실습 06 · 서버 준비 (한 번만)

- Ubuntu 리눅스 서버 1대 (3강 마지막 장 서버 · 클라우드 VM 등) · 방화벽에서 22(SSH) · 8000(API) 포트 열기
- 접속 확인 → 준비 스크립트 복사 · 실행 (저장소 폴더에서)

```bash
ssh ubuntu@<서버IP>
exit
scp scripts/server_setup.sh ubuntu@<서버IP>:~
ssh ubuntu@<서버IP> "sh server_setup.sh"
```

- 하는 일: Docker 설치 · 접속 사용자를 docker 그룹에 추가 · `/opt/taskapi` 생성 (`.env` 에 `APP_PORT=8000`)
- `ubuntu` = 접속 사용자 이름 · 서버마다 다를 수 있음

**배포 전용 SSH 키 만들기 (내 PC)**

```bash
ssh-keygen -t ed25519 -f ~/.ssh/taskapi_deploy -N ""
ssh-copy-id -i ~/.ssh/taskapi_deploy.pub ubuntu@<서버IP>     # 공개키를 서버에 등록 (macOS / Linux)
```

```powershell
# Windows (ssh-copy-id 없음)
type $env:USERPROFILE\.ssh\taskapi_deploy.pub | ssh ubuntu@<서버IP> "cat >> ~/.ssh/authorized_keys"
```

```bash
ssh -i ~/.ssh/taskapi_deploy ubuntu@<서버IP>                 # 키로 접속되는지 확인
```

- 공개키(`taskapi_deploy.pub`) → 서버 · 개인키(`taskapi_deploy`) → GitHub Secrets
- 개인키는 코드 · 채팅에 붙여 넣지 않기

## 7. 실습 06 · GitHub Secrets 등록

저장소 → Settings → Secrets and variables → Actions → **New repository secret**

| 이름 | 값 |
|---|---|
| `SERVER_HOST` | 서버 IP 또는 도메인 |
| `SERVER_USER` | SSH 접속 사용자 (예: `ubuntu`) |
| `SSH_KEY` | 개인키 파일 `~/.ssh/taskapi_deploy` 의 내용 전체 (BEGIN 줄부터 END 줄까지) |

- 비밀값은 코드 · 로그에 남지 않음 (로그에는 `***` 로 표시)

## 8. 실습 06 · main 에 올리고 자동 배포 확인

1. 실습 05 브랜치 → GitHub에서 Pull Request → main 에 merge (또는 Actions → deploy → **Run workflow**)
2. Actions · **deploy**: test → deploy 순서로 초록 체크 · 단계별 로그 확인
3. 확인

```bash
curl http://<서버IP>:8000/api/health
# {"ok":true,"version":"a1b2c3d"}   ← 방금 배포한 커밋 해시
```

## 9. 실습 07 · Claude Code에게 CI/CD 맡기기

프롬프트는 `AGENT_PROMPTS.md` · 저장소 최상위에서 `claude` 실행 후 붙여 넣기

1. workflow 작성 맡기기 · 프롬프트 1(ci.yml) · 프롬프트 2(deploy.yml + remote_deploy.sh) → 결과 파일 직접 읽고 커밋
2. 일부러 배포 실패시키기 · 하나 골라 push
   - 테스트 실패: Variables 에 `FAIL_DEMO` = `1` → **test 빨간색 · deploy 회색(건너뜀)**
   - Secrets 이름 오타: yml 에서 `SERVER_HOST` → `SEVER_HOST`
   - 포트 충돌: 서버 8000 포트를 다른 프로세스가 사용 중
3. 실패 로그 복사 → 프롬프트 3(테스트 실패) · 프롬프트 4(배포 단계 실패)로 원인 · 수정 받기
4. 수정 반영 → main 에 push → test → deploy 초록 체크 · `curl http://<서버IP>:8000/api/health` 로 version 확인
5. 끝나면 Variables 의 `FAIL_DEMO` 삭제

- 막히면 이 폴더의 완성본 workflow(`.github/workflows/`)로 합류

## 참고 · 다른 배포 방식 (서버에서 git pull)

- 서버에 저장소를 받아 두고 서버에서 빌드하는 방식 · 이미지 전송이 없어 단순하지만 서버에 빌드 부담
- 준비: `REPO_URL=https://github.com/<계정>/taskapi.git sh server_setup.sh` (→ `/opt/taskapi/src` 에 클론)
- deploy.yml 의 Build image · Upload and run 단계를 아래 하나로 바꿈

```yaml
      - name: Pull and up
        env:
          TARGET: ${{ secrets.SERVER_USER }}@${{ secrets.SERVER_HOST }}
        run: ssh -i ~/.ssh/id_deploy "$TARGET" "cd /opt/taskapi/src && git pull && docker compose up -d --build"
```

- 비공개 저장소는 서버에 읽기 전용 Deploy key 추가 필요

## 3강 실습 06과의 관계

- Task 필드 · 상태 값(`todo` · `doing` · `review` · `done`) · "완료면 progress = 1" 규칙은 3강 실습 06 `API_SPEC.md` 와 같음
- 실습용으로 줄인 부분: 인증 없음 · DB 대신 메모리 저장 (재시작하면 시드 2건으로 초기화)
