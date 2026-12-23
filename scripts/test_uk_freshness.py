import json
import unittest
from datetime import date
from pathlib import Path

from check_leadership_freshness import calendar_flags, named_with_role, official_page_flags, surname, wikipedia_flags


ROOT = Path(__file__).resolve().parents[1]
TODAY = date(2026, 12, 23)


def company(name="David Lockwood OBE", **extra):
    return {"ticker": "TEST", "roles": {
        "ceo": {"name": name, "roleStartDate": "2020-09-14", "verifiedAt": "2026-12-20", **extra},
        "chair": {"name": "Dame Ruth Cairnie DBE", "roleStartDate": "2019-07-18", "verifiedAt": "2026-12-20"}}}


def kinds(flags):
    return [flag["kind"] for flag in flags]


class NameTests(unittest.TestCase):
    def test_titles_and_honours_are_not_surnames(self):
        for name, expected in {
            "David Lockwood OBE": "lockwood",
            "Lord Wolfson of Aspley Guise": "wolfson",
            "Charles Allen, Lord Allen of Kensington": "allen",
            "Peter Agnefjäll": "agnefjall",
            "Kevin O'Byrne": "byrne",
            "Kevin O’Byrne": "byrne",
        }.items():
            self.assertEqual(surname(name), expected)

    def test_former_chair_still_on_the_board_does_not_count(self):
        page = "Peter Agnefjäll Chair " + "biography " * 20 + "Darren Shapland Non-Executive Director"
        self.assertTrue(named_with_role("Peter Agnefjäll", "chair", page))
        self.assertFalse(named_with_role("Darren Shapland", "chair", page))


class CalendarTests(unittest.TestCase):
    def flags(self, companies, cases=(), candidates=(), seen=None):
        return calendar_flags(companies, {"asOfDate": "2026-08-15", "cases": list(cases)},
                              {"candidates": list(candidates)}, seen or {}, TODAY)

    def test_recent_records_are_quiet(self):
        self.assertEqual(self.flags([company()]), [])

    def test_old_and_never_dated_reviews_are_due(self):
        self.assertEqual(kinds(self.flags([company(verifiedAt="2026-09-01")])), ["recheck-due"])
        self.assertEqual(kinds(self.flags([company(verifiedAt=None)])), ["recheck-due"])

    def test_official_page_sighting_keeps_a_record_fresh(self):
        self.assertEqual(self.flags([company(verifiedAt="2026-09-01")], seen={"TEST:ceo": "2026-12-22"}), [])

    def test_passed_handover_is_flagged_until_completed(self):
        case = {"ticker": "TEST", "role": "ceo", "incumbentName": "David Lockwood OBE", "announcedDate": "2026-01-23",
                "verifiedAt": "2026-12-20", "successorStartDate": "2026-12-23"}
        self.assertEqual(kinds(self.flags([company()], [case])), ["handover-passed"])
        self.assertEqual(self.flags([company()], [{**case, "successorStartDate": "2026-12-24"}]), [])
        self.assertEqual(self.flags([company()], [{**case, "completedAt": "2026-12-23"}]), [])

    def test_departure_before_the_successor_starts_is_flagged(self):
        case = {"ticker": "TEST", "role": "ceo", "incumbentName": "David Lockwood OBE", "announcedDate": "2026-05-06",
                "verifiedAt": "2026-12-20", "incumbentDepartureDate": "2026-12-23", "successorStartDate": "2027-02-01"}
        self.assertEqual(kinds(self.flags([company()], [case])), ["handover-passed"])

    def test_held_correction_and_unread_announcement_are_flagged(self):
        item = {"ticker": "TEST", "status": "pending", "signalTypes": ["succession"], "title": "CEO succession",
                "url": "https://example.com", "detectedAt": "2026-12-20T08:00:00+00:00"}
        self.assertEqual(kinds(self.flags([{**company(), "pendingReview": {"reason": "x"}}], candidates=[item])),
                         ["held-correction", "announcement-unread"])
        self.assertEqual(self.flags([company()], candidates=[{**item, "status": "dismissed"}]), [])


class CrossCheckTests(unittest.TestCase):
    text = "Ruth Cairnie ( Chairwoman ) Harry Holt ( CEO )"

    def test_babcock_style_change_is_caught(self):
        flags = wikipedia_flags([company()], {"TEST": self.text}, [])
        self.assertEqual([(flag["kind"], flag["role"]) for flag in flags], [("wikipedia-disagrees", "ceo")])

    def test_reviewed_disagreement_stays_quiet_until_the_text_changes(self):
        review = {"ticker": "TEST", "role": "ceo", "recordedName": "David Lockwood OBE", "wikipediaText": self.text}
        self.assertEqual(wikipedia_flags([company()], {"TEST": self.text}, [review]), [])
        self.assertEqual(len(wikipedia_flags([company()], {"TEST": self.text + " update"}, [review])), 1)

    def test_role_absent_from_infobox_is_not_a_disagreement(self):
        self.assertEqual(wikipedia_flags([company()], {"TEST": "Ruth Cairnie (Chair)"}, []), [])

    def test_leaving_the_official_page_is_flagged_only_after_a_sighting(self):
        url = "https://example.com/board"
        record = company(currentSourceUrl=url)
        gone = {url: "Harry Holt Chief Executive"}
        self.assertEqual(official_page_flags([record], gone, {}, TODAY), ([], {}))
        flags, seen = official_page_flags([record], gone, {"TEST:ceo": "2026-12-01"}, TODAY)
        self.assertEqual(kinds(flags), ["left-official-page"])
        self.assertEqual(seen, {"TEST:ceo": "2026-12-01"})
        self.assertEqual(official_page_flags([record], {url: None}, {"TEST:ceo": "2026-12-01"}, TODAY)[0], [])


class FrozenCohortTests(unittest.TestCase):
    def test_audit_does_not_read_current_leadership_records(self):
        source = (ROOT / "scripts/build_leadership_calibration.py").read_text(encoding="utf-8")
        self.assertNotIn("leadership_sources", source)
        self.assertNotIn("succession_sources", source)
        cohort = json.loads((ROOT / "data/calibration_cohort_snapshot.json").read_text(encoding="utf-8"))
        babcock = next(row for row in cohort["companies"] if row["ticker"] == "BAB")
        self.assertEqual(babcock["roles"]["ceo"]["name"], "David Lockwood OBE")


if __name__ == "__main__":
    unittest.main()
