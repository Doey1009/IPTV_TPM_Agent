# IPTV TPM Agent

IPTV 앱 TPM 업무를 표준화하고, GitHub를 원본 저장소로 사용해 SOP·SSOT를 Confluence에 게시하기 위한 프로젝트입니다.

## 구조

- `docs/ssot/`: 프로젝트의 기준 정보(Source of Truth)
- `docs/sop/`: 반복 업무 절차(Standard Operating Procedure)
- `agent/`: TPM 업무 Agent 설계 및 구현
- `scripts/`: 문서 검증·Confluence 게시 스크립트
- `.github/workflows/`: 자동화 작업

## 운영 원칙

1. 문서 변경은 GitHub Pull Request로 관리합니다.
2. 승인된 문서만 운영 Confluence에 게시합니다.
3. Confluence는 게시본이며, 원본은 GitHub에 둡니다.
4. API 토큰과 비밀값은 코드에 저장하지 않습니다.

## 로컬 실행

```powershell
python -m pip install -r requirements.txt
Copy-Item .env.example .env
# .env에 Confluence 값을 입력한 뒤
python scripts/publish_confluence.py --dry-run
```

`.env`에는 실제 인증정보를 입력하지만 Git에 커밋하지 않습니다. `.env.example`만 형식 안내용으로 관리합니다.

## GitHub Actions 수동 실행

현재 Confluence 게시 Workflow는 자동 실행되지 않으며 GitHub Actions 화면에서 수동 실행할 때만 동작합니다.

`Settings → Environments → production`에 Secrets를 등록한 경우에만 사용할 수 있습니다.

## GitHub Actions Secrets

- `CONFLUENCE_BASE_URL`: 예: `https://your-company.atlassian.net`
- `CONFLUENCE_EMAIL`: Confluence Bot 계정 이메일
- `CONFLUENCE_API_TOKEN`: Atlassian API Token
- `CONFLUENCE_SPACE_KEY`: 게시 대상 Space Key
- `CONFLUENCE_PARENT_PAGE_ID`: 문서가 생성될 부모 페이지 ID
