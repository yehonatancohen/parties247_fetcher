from utils import slugify_party


def test_slugify_party_includes_day_when_missing_from_title():
    s1 = slugify_party("THURSDAY JIMMYwHO X MAINsTREAM", "2026-12-03T22:30:00")
    s2 = slugify_party("THURSDAY JIMMYwHO X MAINsTREAM", "2026-12-10T22:30:00")
    assert s1 == "thursday-jimmywho-x-mainstream-03-december-2026"
    assert s2 == "thursday-jimmywho-x-mainstream-10-december-2026"


def test_slugify_party_avoids_stutter_when_day_month_in_title():
    assert slugify_party("PARTY 10.12", "2026-12-10T22:30:00") == "party-10-12-december-2026"


def test_count_my_events_counts_event_serials_at_any_depth():
    from scraper import GoOutScraper
    page = {"events": [{"EventSerial": 1, "Title": "a"}, {"EventSerial": 2, "Title": "b",
            "nested": {"tickets": [{"Price": 10}]}}], "meta": {"total": 2}}
    assert GoOutScraper._count_my_events(page) == 2
    assert GoOutScraper._count_my_events({"events": []}) == 0
