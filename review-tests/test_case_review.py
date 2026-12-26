from datetime import timedelta
from types import SimpleNamespace

from django.test import TestCase
from django.utils import timezone

from analyses.models import Analysis, CaseGroup
from analyses.tasks import find_or_create_case_group as match
from analyses.views import AnalysisViewSet
from articles.models import Article, MediaSource


class CaseReviewTests(TestCase):
    def setUp(self):
        self.source = MediaSource.objects.create(name="Test")
        self.now = timezone.now()
        self.group = match("가람항공 고객정보 유출")

    def add(self, group, days, relevant=True, title="테스트 기사"):
        article = Article.objects.create(
            title=title, source=self.source,
            url=f"https://example.invalid/{Article.objects.count()}",
            published_at=self.now - timedelta(days=days),
        )
        return Analysis.objects.create(article=article, case_group=group, is_relevant=relevant)

    def listed(self, grouped=True):
        view = AnalysisViewSet()
        view.action = "list"
        view.request = SimpleNamespace(query_params={"group_by_case": str(grouped).lower()})
        return list(view.get_queryset())

    def test_exact_name_reuses_group(self):
        self.assertEqual(match(self.group.name), self.group)
        self.assertEqual(CaseGroup.objects.count(), 1)

    def test_unrelated_cases_stay_separate(self):
        self.assertNotEqual(match("푸른건설 아파트 하자보수"), self.group)
        self.assertEqual(CaseGroup.objects.count(), 2)

    def test_empty_input_does_not_create_group(self):
        self.assertIsNone(match(""))
        self.assertEqual(CaseGroup.objects.count(), 1)

    def test_recent_headline_fallback(self):
        title = "가람항공 예약시스템 고객정보 무단반출 해외서버 암호화파일 유출경로"
        self.add(self.group, 1, title=title)
        self.assertEqual(match("보안업체 조사", article_title=title), self.group)

    def test_old_headline_excluded(self):
        title = "가람항공 예약시스템 고객정보 무단반출 해외서버 암호화파일 유출경로"
        self.add(self.group, 31, title=title)
        self.assertNotEqual(match("보안업체 조사", article_title=title), self.group)

    def test_latest_relevant_per_case_and_ungrouped(self):
        recent = self.add(self.group, 1)
        old = self.add(self.group, 3)
        self.add(self.group, 0, relevant=False)
        other = self.add(match("푸른건설 아파트 하자보수"), 2)
        loose = [self.add(None, 2), self.add(None, 3)]
        self.assertCountEqual(self.listed(), [recent, other, *loose])
        self.assertCountEqual(self.listed(False), [old, recent, other, *loose])


    def test_only_latest_headline_per_group_is_considered(self):
        title = "가람항공 예약시스템 고객정보 무단반출 해외서버 암호화파일 유출경로"
        self.add(self.group, 2, title=title)
        self.add(self.group, 1, title="다른 제목")
        self.assertNotEqual(match("보안업체 조사", article_title=title), self.group)

    def test_four_shared_keywords_do_not_match(self):
        self.add(self.group, 1, title="가람항공 예약시스템 고객정보 무단반출 해외서버")
        incoming = "가람항공 예약시스템 고객정보 무단반출 암호화파일"
        self.assertNotEqual(match("보안업체 조사", article_title=incoming), self.group)

    def test_five_shared_keywords_match(self):
        self.add(self.group, 1, title="가람항공 예약시스템 고객정보 무단반출 해외서버")
        incoming = "가람항공 예약시스템 고객정보 무단반출 해외서버 암호화파일"
        self.assertEqual(match("보안업체 조사", article_title=incoming), self.group)
