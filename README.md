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

I used a Django subquery to show the latest relevant article per case by publication date, keeping unmatched articles visible for review.

[Case matching](https://github.com/ken-do-it/law_news_c_v2/blob/main/backend/analyses/tasks.py#L354-L448) · [Headline matching · d6778f3](https://github.com/ken-do-it/law_news_c_v2/commit/d6778f31c8400ce834fa5bfb8239c25e05898d9c)

I expanded the stop-word list and added a keyword check when case name matching fails. For each case, the check uses only the latest headline published in the past 30 days. The minimum was three shared keywords in my commit. It later changed to five in the team repository.

Follow the team’s React code from review filters to the dashboard. [List filters](https://github.com/ken-do-it/law_news_c_v2/blob/main/frontend/src/pages/AnalysisList.tsx#L67-L74) · [Suitability chart](https://github.com/ken-do-it/law_news_c_v2/blob/main/frontend/src/pages/Dashboard.tsx#L465-L506)

## Local development

[Setup and technical guide (한국어)](./PROJECT-GUIDE.md) · You can review the linked code without running the project.

Once the development environment is configured as described in the guide, run the following commands in order. **just setup → just superuser → just dev**
