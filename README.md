# LawNGood · Legal News Analytics

[![Review tests](https://github.com/ken-do-it/law_news_c_v2/actions/workflows/review-tests.yml/badge.svg?branch=main)](https://github.com/ken-do-it/law_news_c_v2/actions/workflows/review-tests.yml)

[View runs](https://github.com/ken-do-it/law_news_c_v2/actions/workflows/review-tests.yml) · [Run locally](./TESTING.md)

GitHub Actions runs this suite on pushes and pull requests to `main`, or manually. Nine tests cover case matching and article selection using in-memory SQLite. They exclude PostgreSQL and HTTP requests.

[한국어](./README.ko.md) · [Run 9 tests](./TESTING.md) · [Kijin Lee](https://github.com/ken-do-it) · [Case study](https://kenjustdoit.com/en/#/project/lawnews) · [Resume](https://kenjustdoit.com/en/#/resume) · [kenjustdoitkr@gmail.com](mailto:kenjustdoitkr@gmail.com)

**LikeLion Rocket Team internship · Client project · Feb–Mar 2026 (about one month) · Contributed to article grouping, the Django API and React review views**  
Django REST Framework · React · TypeScript

When multiple outlets covered the same case, reviewers saw repeated reports. I worked on two parts of the team’s system, matching incoming articles and choosing which ones to show.

## My contribution

[Django query](https://github.com/ken-do-it/law_news_c_v2/blob/main/backend/analyses/views.py#L149-L180) · [Representative articles · 0a74387](https://github.com/ken-do-it/law_news_c_v2/commit/0a74387a10bfcf9089a0dae094076928fbdc0996)

I grouped reports in the list without deleting older articles. My Django subquery selects the latest relevant report per case and keeps relevant reports without a case visible as separate entries.

The 30-day window applies only to headline matching. The grouped list selects the latest relevant report for each case regardless of age. In the test, a newer irrelevant report did not displace the latest relevant one. Two reports without a case stayed separate. Turning grouping off brought the older relevant report back into the results. [List query test](https://github.com/ken-do-it/law_news_c_v2/blob/main/review-tests/test_case_review.py#L55-L63)

[Case matching](https://github.com/ken-do-it/law_news_c_v2/blob/main/backend/analyses/tasks.py#L354-L455) · [Headline matching · d6778f3](https://github.com/ken-do-it/law_news_c_v2/commit/d6778f31c8400ce834fa5bfb8239c25e05898d9c)

I expanded the stop-word list and added a headline check when case names did not match. My commit required at least three shared keywords. A teammate later raised the minimum to four and then five. The comparison uses the latest headline per case from the past 30 days. If no case qualifies, the service creates a new group.

[Team change from 3 to 4](https://github.com/ken-do-it/law_news_c_v2/commit/0ed5b7a7da4e93e03ef152e27c3f8779848b8623) · [Team change from 4 to 5](https://github.com/ken-do-it/law_news_c_v2/commit/773233361d9e0c25d8b3d44d8479b8025a81aac1)

Follow the team’s React code from review filters to the dashboard. [List filters](https://github.com/ken-do-it/law_news_c_v2/blob/main/frontend/src/pages/AnalysisList.tsx#L67-L74) · [Suitability chart](https://github.com/ken-do-it/law_news_c_v2/blob/main/frontend/src/pages/Dashboard.tsx#L465-L506)

## Local development

[Setup and technical guide (한국어)](./PROJECT-GUIDE.md) · You can review the linked code without running the project.

Once the development environment is configured as described in the guide, run the following commands in order. **just setup → just superuser → just dev**
