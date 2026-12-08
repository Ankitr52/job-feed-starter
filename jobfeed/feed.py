"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re
from urllib.parse import urlsplit

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = " ".join(city.split())
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def _clean(text):
    return " ".join(text.split()).lower()

def _clean_url(url):
    parts = urlsplit(url.strip())
    query = "&".join(p for p in parts.query.split("&") if not p.startswith("utm_"))
    return parts._replace(query=query).geturl()

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city + URL, ignoring utm_*)."""
    seen, out = set(), []
    for j in jobs:
        k = (_clean(j["company"]), _clean(j["title"]),
             normalize_city(j["city"]).lower(), _clean_url(j.get("url", "")))
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city, role and fresher status, newest first."""
    out = dedupe(jobs)
    if fresher_only:
        out = [j for j in out if is_fresher(j)]
    if city:
        wanted = normalize_city(city).lower()
        out = [j for j in out if normalize_city(j["city"]).lower() == wanted]
    if role_contains:
        role = _clean(role_contains)
        out = [j for j in out if role in _clean(j["title"])]
    out.sort(key=lambda j: j["posted_on"], reverse=True)
    return [dict(j, city=normalize_city(j["city"])) for j in out]
