import copy
import json
import unittest
from datetime import date, timedelta
from pathlib import Path

from build_leadership_radar import profit_warnings_by_company, succession_by_company
from monitor_issuer_announcements import is_noise


DATA = Path(__file__).resolve().parents[1] / "data"


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


class LaterEvidenceTests(unittest.TestCase):
    """Evidence newer than the cohort date is accepted only with its own check date."""

    def warning_errors(self, **changes):
        source = load("profit_warning_sources.json")
        event = copy.deepcopy(next(e for e in source["events"] if e["id"] == "jd-2026-11-19-guidance-cut"))
        event.update(changes)
        source["events"] = [{key: value for key, value in event.items() if value is not None}]
        return profit_warnings_by_company(source, {"JD"})[1]

    def test_checked_later_warning_is_accepted(self):
        self.assertEqual(self.warning_errors(), [])

    def test_unchecked_later_warning_is_rejected(self):
        self.assertTrue(self.warning_errors(verifiedAt=None))

    def test_warning_after_its_own_check_is_rejected(self):
        self.assertTrue(self.warning_errors(verifiedAt="2026-11-18"))

    def test_future_check_is_rejected(self):
        self.assertTrue(self.warning_errors(verifiedAt=(date.today() + timedelta(days=2)).isoformat()))

    def test_unchecked_later_succession_is_rejected(self):
        successions = load("succession_sources.json")
        companies = load("leadership_sources.json")["companies"] + load("leadership_sources_expansion.json")["companies"]
        indexed = {company["ticker"]: company for company in companies}
        self.assertEqual(succession_by_company(successions, indexed)[1], [])
        case = next(c for c in successions["cases"] if c["ticker"] == "BBOX")
        del case["verifiedAt"]
        self.assertTrue(succession_by_company(successions, indexed)[1])


class MonitorNoiseTests(unittest.TestCase):
    def noise(self, ticker, title, url):
        return is_noise(ticker, title, url, 2026)

    def test_mislabelled_and_archived_links_are_skipped(self):
        self.assertTrue(self.noise("MTLN", "Nine Months 2026 Trading Update", "https://www.metlen.com/media/x/pdmr_notification_-21-12-2026.pdf"))
        self.assertTrue(self.noise("MTLN", "Nine Months 2026 Trading Update", "https://www.metlen.com/media/x/metlen_buyback-weekly.pdf"))
        self.assertTrue(self.noise("CCEP", "Financial release", "https://www.cocacolaep.com/assets/2019/CCEP-Q3-Trading-Update.pdf"))
        self.assertTrue(self.noise("AMC", "Oxford Metrics", "https://www.investegate.co.uk/announcement/rns/oxford-metrics--omg/grant-of-options-to-ceo/9941700"))

    def test_real_news_is_kept(self):
        self.assertFalse(self.noise("JD", "Q3 2026/27 trading statement", "https://www.jdplc.com/q3-2026-27-trading-statement/"))
        self.assertFalse(self.noise("X", "Half year results and share buyback", "https://x.com/half-year-results-and-share-buyback"))
        self.assertFalse(self.noise("SN", "Third quarter trading update", "https://www.investegate.co.uk/announcement/rns/smith-nephew--sn./third-quarter/9856829"))
        self.assertFalse(self.noise("CCEP", "Guidance for 2026 against 2024", "https://www.cocacolaep.com/guidance"))


if __name__ == "__main__":
    unittest.main()
