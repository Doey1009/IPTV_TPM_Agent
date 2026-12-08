# TPM Agent

## 1차 기능 범위

- GitHub Issue 조회
- 마감·지연 업무 요약
- 회의록에서 Action Item 후보 추출
- SOP/SSOT 초안 생성
- 승인된 문서의 Confluence 게시 요청

## 권한 원칙

- 조회: 자동 허용
- 초안 생성: 자동 허용
- Pull Request 생성: 자동 허용
- 운영 Confluence 게시: 사람 승인 필요
- 문서 삭제: 관리자만 허용

구현 시 Agent가 운영 문서를 직접 덮어쓰지 않도록 하고, 모든 변경은 PR 또는 승인 절차를 거치게 합니다.
