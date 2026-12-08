# Notes (Backend track)
- Broke: min_years took the last number; now takes the lowest.
- Broke: city aliases were case-sensitive.
- Broke: dedupe did not ignore case or utm_* tracking params.
- Added: search() and GET /jobs (Flask), deployed on Render.
- Moved conftest.py to the root because plain pytest -q failed.
- Not done: no dedicated tests for search(); checked by hand.
- Threw away: a temporary script I used to check search() by hand.