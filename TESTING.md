# LawNGood · 9 automated tests

[한국어](./TESTING.ko.md)

I added these regression tests after the project for code review. I ran them on Windows against the public revision below with the test files added. Initial dependency installation requires internet access. No production keys, personal data or .env files are needed.

Tested source · [51d415e](https://github.com/ken-do-it/law_news_c_v2/tree/51d415e969fa45a6277b8605b7ac893147cd0265)  
Python 3.12.11 · uv 0.8.22  
Test source · [review-tests/test_case_review.py](./review-tests/test_case_review.py)

## Run from the repository root

Check that the review-tests directory contains the test file linked above.

~~~sh
uv run --frozen python -B review-tests/run.py
~~~

Success · **Ran 9 tests … OK** · Exit code 0. Check the count and confirm that no tests were skipped.

## What to verify

- Reuse an exact case name, separate unrelated cases and ignore empty input (3).
- Compare recent and 31-day-old headlines, check that only the latest headline per case counts, and exercise both sides of the four/five shared keyword boundary (5).
- Compare grouped and ungrouped results, including older reports, irrelevant reports and articles without a case (1).

## Scope

uv installs from the repository’s uv.lock. The suite runs the Django models, matching function and list query in memory with SQLite. It skips app migrations, PostgreSQL, HTTP, collection and AI analysis. The keyword threshold belongs to the team revision below.

## Troubleshooting

Check that you are at the repository root with Python 3.12 and uv available.

If an assertion fails, compare its expected and actual values and confirm the source revision above.
