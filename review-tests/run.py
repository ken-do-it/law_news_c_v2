"""Run only the review suite with synthetic data and no project settings."""
import sys
from pathlib import Path

import django
from django.conf import settings
from django.test.runner import DiscoverRunner

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))
settings.configure(
    SECRET_KEY="isolated-review-only", USE_TZ=True, TIME_ZONE="Asia/Seoul",
    DATABASES={"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}},
    INSTALLED_APPS=["django.contrib.contenttypes", "django.contrib.auth", "articles", "analyses"],
    MIGRATION_MODULES={"articles": None, "analyses": None},
    DEFAULT_AUTO_FIELD="django.db.models.BigAutoField",
)
django.setup()

class ReviewRunner(DiscoverRunner):
    def build_suite(self, *args, **kwargs):
        suite = super().build_suite(*args, **kwargs)
        if not suite.countTestCases():
            raise SystemExit("No review tests discovered")
        return suite


runner = ReviewRunner(verbosity=2, interactive=False)
raise SystemExit(bool(runner.run_tests(["test_case_review"])))
