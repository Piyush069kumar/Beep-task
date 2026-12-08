## What broke
- `normalize_city` did case-sensitive `CITY_ALIASES` lookups, missing cities like "Bangalore" and "Delhi".
- `min_years` took `nums[-1]` instead of the lowest number, dropping "0-2 yrs" and "1-3 years" fresher jobs.
- `dedupe` used raw case-sensitive keys, failing to remove duplicate posts with the same company, title, and city.
## What I changed
- Fixed `normalize_city`, `min_years`, and `dedupe` in `jobfeed/feed.py` and added `search(..., fresher_only=True)` sorted newest first.
- Built a Flask `GET /jobs` HTTP API in `app.py` and a mobile-first `index.html` page with a city filter and search box.
## What I threw away / skipped
- Kept `app.py` minimal — skipped custom error middleware, pagination, and in-memory caching to fit the 60–90 min scope.