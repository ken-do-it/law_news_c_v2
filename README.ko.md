# LawNGood · 법률 뉴스 분석

[![자동화 테스트](https://github.com/ken-do-it/law_news_c_v2/actions/workflows/review-tests.yml/badge.svg?branch=main)](https://github.com/ken-do-it/law_news_c_v2/actions/workflows/review-tests.yml)

[실행 기록](https://github.com/ken-do-it/law_news_c_v2/actions/workflows/review-tests.yml) · [로컬 실행 방법](./TESTING.ko.md)

`main`에 푸시하거나 `main` 대상 풀 리퀘스트를 열거나 갱신하면 자동 실행됩니다. 수동 실행도 가능합니다. 사건 매칭과 대표 기사 조회 9개를 메모리 SQLite에서 검증합니다. PostgreSQL과 HTTP 요청은 제외합니다.

[English](./README.md) · [테스트 9개 실행](./TESTING.ko.md) · [이기진](https://github.com/ken-do-it) · [프로젝트 사례](https://kenjustdoit.com/#/project/lawnews) · [이력서](https://kenjustdoit.com/#/resume) · [kenjustdoitkr@gmail.com](mailto:kenjustdoitkr@gmail.com)

**멋쟁이사자처럼 로켓단 인턴십 · 고객사 프로젝트 · 2026.02–03 (약 1개월) · 기사 그룹화와 Django API, React 분석 화면 개선에 참여**  
Django REST Framework · React · TypeScript

여러 매체가 같은 사건을 보도하면 검토 목록에 비슷한 기사가 반복됩니다. 저는 팀의 기사 분류와 목록 조회 로직을 수정했습니다.

## 내가 맡은 부분

[대표 기사 조회](https://github.com/ken-do-it/law_news_c_v2/blob/main/backend/analyses/views.py#L149-L180) · [대표 기사 조회 · 0a74387](https://github.com/ken-do-it/law_news_c_v2/commit/0a74387a10bfcf9089a0dae094076928fbdc0996)

같은 사건의 보도가 목록을 채우지 않도록 Django 서브쿼리로 발행일이 가장 최근인 관련 기사 한 건을 선택했습니다. 사건 미분류 기사는 별도로 남겼습니다.

[사건 매칭](https://github.com/ken-do-it/law_news_c_v2/blob/main/backend/analyses/tasks.py#L354-L448) · [제목 키워드 비교 · d6778f3](https://github.com/ken-do-it/law_news_c_v2/commit/d6778f31c8400ce834fa5bfb8239c25e05898d9c)

저는 불용어 목록을 확장하고 사건명으로 매칭되지 않을 때 제목 키워드를 비교하는 단계를 추가했습니다. 비교 대상은 최근 30일 안에 발행된 기사 중 사건별 최신 한 건입니다. 공통 키워드의 최소 개수는 제 커밋에서 3개였고 이후 팀 코드에서 5개로 변경됐습니다.

팀 코드에서 검토 조건이 전달되는 과정과 결과 차트를 확인할 수 있습니다. [목록 필터](https://github.com/ken-do-it/law_news_c_v2/blob/main/frontend/src/pages/AnalysisList.tsx#L67-L74) · [적합도 차트](https://github.com/ken-do-it/law_news_c_v2/blob/main/frontend/src/pages/Dashboard.tsx#L465-L506)

## 개발 환경

[설치 및 기술 문서](./PROJECT-GUIDE.md) · 코드 검토에는 로컬 실행이 필요하지 않습니다.

별도 개발 환경에서 문서에 따라 설정을 마친 뒤 사용할 명령입니다. **just setup → just superuser → just dev**
