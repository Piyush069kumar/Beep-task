from jobfeed.feed import normalize_city, min_years, is_fresher, dedupe

def test_city_aliases_ignore_case():
    assert normalize_city("bangalore") == "Bengaluru"
    assert normalize_city("Bangalore") == "Bengaluru"
    assert normalize_city("PUNE") == "Pune"

    assert normalize_city("navi mumbai") == "Mumbai"
    assert normalize_city("Navi Mumbai") == 'Mumbai'

    assert normalize_city("delhi") == "New Delhi"


def test_min_years_takes_the_lowest_number():
    assert min_years("0-2 yrs") == 0
    assert min_years("1-3 years") == 1
    assert min_years("5+ years") == 5

def test_dedupe_ignores_case_and_tracking_params():
    a = {"company": "Acme Labs", "title": "Data Analyst", "city": "Pune", "url": "https://x/1"}
    b = {"company": "Acme Labs", "title": "DATA ANALYST", "city": "pune", "url": "https://x/1?utm_source=feed"}
    assert len(dedupe([a, b])) == 1


# Search 
from jobfeed.feed import fresher_feed, load, search


SAMPLE_JOBS = [
    {
        "id": "1",
        "title": "Data Analyst",
        "company": "Acme Labs",
        "city": "PUNE",
        "experience": "0-2 yrs",
        "posted_on": "2026-11-10",
        "url": "https://x/1",
    },
    {
        "id": "2",
        "title": "DATA ANALYST",
        "company": "Acme Labs",
        "city": "pune",
        "experience": "0-2 yrs",
        "posted_on": "2026-11-10",
        "url": "https://x/1?utm_source=feed",
    },
    {
        "id": "3",
        "title": "Backend Engineer",
        "company": "Quanta AI",
        "city": "bangalore",
        "experience": "1-3 years",
        "posted_on": "2026-11-20",
        "url": "https://x/3",
    },
    {
        "id": "4",
        "title": "Senior Data Analyst",
        "company": "Orbit Retail",
        "city": "Pune",
        "experience": "5+ years",
        "posted_on": "2026-11-25",
        "url": "https://x/4",
    },
]


def test_search_defaults_to_fresher_only_and_newest_first():
    res = search(SAMPLE_JOBS)
    assert [j["id"] for j in res] == ["3", "1"]
    assert res[0]["city"] == "Bengaluru"
    assert res[1]["city"] == "Pune"


def test_search_filters_by_city_alias_and_case():
    res = search(SAMPLE_JOBS, city="Bangalore")
    assert [j["id"] for j in res] == ["3"]


def test_search_filters_by_role_case_insensitive():
    res = search(SAMPLE_JOBS, role_contains="analyst")
    assert [j["id"] for j in res] == ["1"]


def test_search_fresher_only_false_includes_senior_roles():
    res = search(SAMPLE_JOBS, city="pune", role_contains="analyst", fresher_only=False)
    assert [j["id"] for j in res] == ["4", "1"]


def test_search_ignores_blank_filters_and_missing_posted_on():
    jobs = [{"title": "Intern", "company": "A", "city": "delhi", "experience": "Fresher"}]
    res = search(jobs, city="   ", role_contains="  ")
    assert len(res) == 1
    assert res[0]["city"] == "New Delhi"


def test_search_matches_fresher_feed_sorted_newest_first():
    jobs = load()
    res = search(jobs)
    feed = fresher_feed(jobs)
    assert len(res) == len(feed)
    dates = [j["posted_on"] for j in res]
    assert dates == sorted(dates, reverse=True)
