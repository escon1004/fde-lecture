# 4강 실습 07 · Claude Code 프롬프트 예시

CI/CD 작업을 Claude Code에게 맡길 때 쓰는 프롬프트 · 저장소 최상위에서 `claude` 실행 후 붙여 넣기

- 비밀값(SSH 키 · 서버 IP)은 프롬프트에 넣지 않음 → Secrets **이름**만 알려 주기
- 결과 파일은 꼭 직접 읽어 보고 커밋

## 1. CI workflow 작성

```
이 저장소는 FastAPI 서버(app/main.py)와 pytest 테스트(tests/)가 있어.
.github/workflows/ci.yml 을 만들어 줘.

- 실행 시점: main 이외 브랜치 push, 모든 Pull Request
- Python 3.13, pip 캐시 사용, requirements.txt 설치 후 pytest -v
- 다른 workflow 에서 재사용할 수 있게 workflow_call 도 추가
- 작업 시간 제한 10분
- 파일 맨 위에 언제 · 무엇을 하는지 한국어 주석 3줄

만든 뒤 로컬에서 pytest 가 통과하는지 확인하고 결과를 알려 줘.
```

## 2. 배포 workflow 작성

```
.github/workflows/deploy.yml 을 만들어 줘. main 에 push 되면 서버에 배포하는 workflow 야.

- 먼저 ci.yml 을 재사용해 테스트하고, 통과해야만 배포
- 배포: Dockerfile 로 이미지 빌드 → docker save 로 압축 → scp 로 서버 /tmp 에 업로드
  → ssh 로 scripts/remote_deploy.sh 실행 (docker load → docker compose up -d)
- Secrets 이름: SERVER_HOST, SERVER_USER, SSH_KEY (값은 내가 GitHub에 등록함)
- 배포가 겹치지 않게 concurrency 설정
- 마지막에 http://SERVER_HOST:8000/api/health 가 200 인지 최대 1분 확인

scripts/remote_deploy.sh 도 같이 만들어 줘. 서버의 /opt/taskapi 에서 실행되고,
실패하면 컨테이너 로그 50줄을 출력하고 종료 코드 1로 끝나게.
비밀값을 echo 하거나 파일에 쓰는 코드는 넣지 마.
```

## 3. 실패 로그 분석

```
GitHub Actions 의 test 단계가 실패했어. 아래 로그를 보고

1) 실패 원인을 한 줄로
2) 테스트가 틀렸는지, 코드가 틀렸는지 판단과 근거
3) 고칠 파일과 수정 내용 (최소한으로)

을 알려 줘. 바로 고치지 말고 먼저 설명만 해 줘.

--- 로그 ---
(Actions 화면의 실패한 단계 로그를 여기에 붙여 넣기)
```

- 예상 답: `test_title_max_length` 는 50자 제한을 기대하는데 API에 제한이 없음 → 테스트가 새 규칙, 코드 수정 필요 → `TaskCreate.title` 에 `max_length=50`

## 4. 배포 실패 진단 (테스트는 통과, 배포 단계 실패)

```
deploy workflow 에서 test 는 통과했는데 "Upload and run" 단계가 실패했어.
로그는 아래와 같아. 원인 후보를 가능성 높은 순서로 3개 들고,
각각 내가 확인할 방법(GitHub 설정 화면 위치 또는 서버에서 칠 명령)을 알려 줘.
workflow 파일은 아직 고치지 마.

--- 로그 ---
(예: Permission denied (publickey) / Host key verification failed / docker: permission denied)
```

- 자주 나오는 원인: `SSH_KEY` 에 개인키 일부만 붙여 넣음 · 공개키를 서버에 등록 안 함 · 사용자가 docker 그룹에 없음(다시 로그인 필요) · 방화벽 포트 닫힘
