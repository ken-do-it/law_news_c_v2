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

같은 사건을 다룬 기사들을 삭제하지 않고 목록에서만 묶었습니다. Django 서브쿼리로 사건별 최신 관련 기사 한 건을 고르고, 사건이 지정되지 않은 관련 기사는 각각 표시했습니다.

30일 조건은 제목 비교에만 적용됩니다. 목록에서는 기간과 관계없이 사건별로 발행일이 가장 최근인 관련 기사를 고릅니다. 테스트에서 같은 사건의 관련 기사 두 건보다 더 최근에 나온 무관 기사는 제외됐고, 사건이 지정되지 않은 관련 기사 두 건은 각각 남았습니다. 묶음을 해제하면 이전 관련 기사도 다시 표시됐습니다. [목록 조회 테스트](https://github.com/ken-do-it/law_news_c_v2/blob/main/review-tests/test_case_review.py#L55-L63)

[사건 매칭](https://github.com/ken-do-it/law_news_c_v2/blob/main/backend/analyses/tasks.py#L354-L455) · [제목 키워드 비교 · d6778f3](https://github.com/ken-do-it/law_news_c_v2/commit/d6778f31c8400ce834fa5bfb8239c25e05898d9c)

저는 불용어 목록을 확장하고 사건명으로 찾지 못할 때 제목 키워드를 비교하는 단계를 추가했습니다. 제 커밋에서는 공통 키워드가 최소 3개 필요했습니다. 이후 팀원이 4개, 다시 5개로 올렸습니다. 최근 30일 내 사건별 최신 기사 제목만 비교하며, 조건에 맞는 사건이 없으면 새 그룹을 만듭니다.

[팀 변경 3→4](https://github.com/ken-do-it/law_news_c_v2/commit/0ed5b7a7da4e93e03ef152e27c3f8779848b8623) · [팀 변경 4→5](https://github.com/ken-do-it/law_news_c_v2/commit/773233361d9e0c25d8b3d44d8479b8025a81aac1)

팀 코드에서 검토 조건이 전달되는 과정과 결과 차트를 확인할 수 있습니다. [목록 필터](https://github.com/ken-do-it/law_news_c_v2/blob/main/frontend/src/pages/AnalysisList.tsx#L67-L74) · [적합도 차트](https://github.com/ken-do-it/law_news_c_v2/blob/main/frontend/src/pages/Dashboard.tsx#L465-L506)

## 개발 환경

[설치 및 기술 문서](./PROJECT-GUIDE.md) · 코드 검토에는 로컬 실행이 필요하지 않습니다.

별도 개발 환경에서 문서에 따라 설정을 마친 뒤 사용할 명령입니다. **just setup → just superuser → just dev**
