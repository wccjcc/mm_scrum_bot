# SSAFY 스크럼 리마인드 Mattermost Bot 구축기

## 1. 배경

SSAFY 프로젝트기간동안 매일 아침 데일리 스크럼을 진행했다.
데일리스크럼의 내용을 각자 팀 노션의 칸에 적기로 하면서, 잊어버리는 경우를 대비해서 데일리스크럼 작성과 JIRA 확인을 리마인드 해주기 위해 Mattermost와 연동하여 하루에 두번 알람 메세지를 보내는 봇을 만들기로 하였다. 

목표 : 
- 서버 비용 최소화 
- 정확한 시간 실행


## 2. 전체 아키텍처

```
cron-job.org
        ↓ (POST)
GitHub repository_dispatch API
        ↓
GitHub Actions
        ↓
uv 기반 Python 실행
        ↓
Mattermost Incoming Webhook
        ↓
채널 알림 전송
```

**기술 스택**

- Python 3.12
- uv 
- GitHub Actions
- cron-job.org
- Mattermost Incoming Webhook

## 3. uv 도입

기존 venv 대신 uv를 사용했다.

**이유**

- Rust 기반으로 매우 빠른 패키지 설치
- 가상환경 자동 관리
- pyproject.toml 기반 의존성 관리
- uv.lock을 통한 완전한 버전 고정
- CI/CD 환경에서 재현성 보장


## 4. GitHub Actions 구성

**workflow_dispatch (수동 실행 테스트용)**

```
workflow_dispatch:
  inputs:
    job:
      type: choice
      options: [scrum_am, scrum_pm, all]
```

**repository_dispatch (외부 트리거용)**

```
repository_dispatch:
  types: [scrum_am, scrum_pm, all]
```

## 5. 스케줄링 설계

GitHub Actions schedule (cron)을 사용하지 않은 이유

**문제**

- 실행 시간 지연 발생 가능성

**✅ 해결**

외부 스케줄러 → GitHub API 트리거 방식으로 변경

cron-job.org에서 다음 API 호출:

```
POST https://api.github.com/repos/<OWNER>/<REPO>/dispatches
```

Body:

```
{
  "event_type": "scrum_am" //이벤트 타입
}
```

이 방식은 지연 없이 정확히 실행된다.

## 6. 트러블슈팅 기록

### 6.1 404 Not Found 발생

**원인**

- API URL 오타

**해결**

정확한 endpoint 확인 후 해결.

### 6.2 403 Forbidden 발생

에러 메시지:

```
{
  "message": "Resource not accessible by personal access token"
}
```

**원인**

Fine-grained PAT 권한 부족.

repository_dispatch는 단순히 Actions 권한만으로는 부족한 경우가 있다.

**해결**

Fine-grained PAT에 다음 권한 추가:

- ✅ Actions: Read and write
- ✅ Contents: Read and write

권한 추가 후 204 No Content 응답 확인.
터미널에서 curl로 똑같은 요청을 재현해 보는 식으로 토큰 문제 원인을 찾아낼 수 있었다. 

## 7. 보안 설계

- Mattermost Webhook URL → GitHub Repository Secrets 저장
- PAT → cron-job.org에만 보관
- Fine-grained 토큰 사용 (레포 한정 접근)
- 최소 권한 원칙 적용

## 8. 최종 동작 시간

- 08:50 → 아침 스크럼 리마인드
- 21:30 → 저녁 준비 리마인드
- 주말/공휴일 자동 제외 (`holidays.KR()` 활용)

## 9. 배운 점

1. GitHub Actions는 단순 CI 도구가 아니다

→ Serverless Job Runner로 활용 가능

2. Fine-grained PAT는 권한 설계가 중요하다

→ 최소 권한을 주되, 필요한 범위는 정확히 이해해야 한다

## 10. 개선 가능성

- 실패 시 재시도 로직 추가
- 멘션 정책 분리 (`@channel` / `@here`)
- PR 생성 시 자동 알림 확장


