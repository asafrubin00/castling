#!/usr/bin/env python3
"""Flag UK CEO and Chair facts that look out of date, so a person rechecks them.

This never edits a leadership fact. It compares the curated records with the
calendar, the succession review queue, each issuer's own leadership page and
Wikipedia, then writes one list of facts that need a human look.
"""

from __future__ import annotations

import argparse
import json
import re
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from pathlib import Path
from typing import Any
from urllib.parse import quote, unquote

import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from build_leadership_radar import ROSTER_URL


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
REPORT_PATH = DATA / "leadership_freshness.json"
REVIEWS_PATH = DATA / "leadership_freshness_reviews.json"
WIKIPEDIA_PAGE = "https://en.wikipedia.org/wiki/"
USER_AGENT = "ProxyWarsGovernanceResearch/1.0 (+leadership-freshness; review-only)"
ROLES = ("ceo", "chair")
RECHECK_DAYS = 90
OPEN_SUCCESSION_RECHECK_DAYS = 45
UNREAD_ANNOUNCEMENT_DAYS = 3
ROLE_WORDS = {
    "ceo": r"chief executive|\bceo\b",
    "chair": r"\bchair(?:man|woman|person)?\b",
}
POST_NOMINALS = {"cbe", "obe", "dbe", "mbe", "kbe", "dso", "am", "jr"}


def normalise(value: str) -> str:
    folded = unicodedata.normalize("NFKD", value.replace("ł", "l").replace("ø", "o").replace("’", "'"))
    return re.sub(r"[^a-z]+", " ", folded.encode("ascii", "ignore").decode().lower()).strip()


def surname(name: str) -> str:
    peer = re.match(r"^(?:Lord|Lady|Baroness)\s+(\S+)\s+of\s", name)
    if peer:
        return normalise(peer.group(1))
    words = [word for word in normalise(name.split(",")[0]).split() if word not in POST_NOMINALS]
    return words[-1]


def named_in(name: str, text: str) -> bool:
    return surname(name) in normalise(text).split()


def named_with_role(name: str, role: str, text: str) -> bool:
    """True when the surname sits next to the role title, not merely on the page."""
    flat = normalise(text)
    for match in re.finditer(rf"\b{re.escape(surname(name))}\b", flat):
        if re.search(ROLE_WORDS[role], flat[max(0, match.start() - 50):match.end() + 60]):
            return True
    return False


def days_since(value: str, today: date) -> int:
    return (today - date.fromisoformat(value[:10])).days


def calendar_flags(
    companies: list[dict[str, Any]],
    successions: dict[str, Any],
    queue: dict[str, Any],
    seen: dict[str, str],
    today: date,
) -> list[dict[str, str]]:
    """Checks that need no network: overdue reviews, passed handovers, unread news."""
    flags: list[dict[str, str]] = []

    def add(kind: str, ticker: str, role: str, detail: str) -> None:
        flags.append({"kind": kind, "ticker": ticker, "role": role, "detail": detail})

    tickers = {company["ticker"] for company in companies}
    for company in companies:
        ticker = company["ticker"]
        if company.get("pendingReview"):
            add("held-correction", ticker, "", "A known correction is held back and the published fact may be wrong.")
        for role in ROLES:
            record = company["roles"][role]
            if record.get("status") == "not-applicable":
                continue
            checked = max(record.get("verifiedAt") or successions["asOfDate"], seen.get(f"{ticker}:{role}", ""))
            if days_since(checked, today) > RECHECK_DAYS:
                add("recheck-due", ticker, role, f"{record['name']} was last confirmed on {checked}.")
    for case in successions["cases"]:
        if case.get("completedAt") or case["ticker"] not in tickers:
            continue
        # The earlier date matters: an interim may hold the role between the two.
        handover = min(filter(None, (case.get("successorStartDate"), case.get("incumbentDepartureDate"))), default=None)
        if handover and handover <= today.isoformat():
            add("handover-passed", case["ticker"], case["role"],
                f"{case['incumbentName']} is still shown, but the handover date was {handover}.")
        checked = case.get("verifiedAt") or case["announcedDate"]
        if days_since(checked, today) > OPEN_SUCCESSION_RECHECK_DAYS:
            add("succession-recheck-due", case["ticker"], case["role"],
                f"This open succession was last checked on {checked}.")
    for item in queue["candidates"]:
        if (item["status"] == "pending" and "succession" in item.get("signalTypes", [])
                and item["ticker"] in tickers and days_since(item["detectedAt"], today) >= UNREAD_ANNOUNCEMENT_DAYS):
            add("announcement-unread", item["ticker"], "", f"{item['title'][:120]} ({item['url']})")
    return flags


def wikipedia_flags(
    companies: list[dict[str, Any]],
    key_people: dict[str, str],
    reviews: list[dict[str, str]],
) -> list[dict[str, str]]:
    """Flag a recorded leader missing from Wikipedia, unless that same text was already reviewed."""
    reviewed = {(row["ticker"], row["role"], row["recordedName"], row["wikipediaText"]) for row in reviews}
    flags = []
    for company in companies:
        text = key_people.get(company["ticker"])
        if not text:
            continue
        for role in ROLES:
            name = company["roles"][role].get("name")
            # Without a title for this role, the infobox says nothing about who holds it.
            if not name or not re.search(ROLE_WORDS[role], normalise(text)) or named_in(name, text):
                continue
            if (company["ticker"], role, name, text) in reviewed:
                continue
            flags.append({"kind": "wikipedia-disagrees", "ticker": company["ticker"], "role": role,
                          "detail": f"Castling shows {name}; Wikipedia lists: {text}"})
    return flags


def fetch_wikipedia_titles(session: requests.Session) -> dict[str, str]:
    response = session.get(ROSTER_URL, timeout=30)
    response.raise_for_status()
    titles = {}
    for row in BeautifulSoup(response.text, "html.parser").select("table tr"):
        cells = row.find_all("td")
        link = cells[0].find("a", href=True) if len(cells) >= 3 else None
        if link and "/wiki/" in link["href"]:
            titles[cells[1].get_text(strip=True)] = unquote(link["href"].split("/wiki/")[1].split("#")[0])
    return titles


def fetch_key_people(session: requests.Session, title: str) -> str | None:
    response = session.get(WIKIPEDIA_PAGE + quote(title), timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    for row in soup.select("table.infobox tr"):
        header, cell = row.find("th"), row.find("td")
        if header and cell and normalise(header.get_text(" ")) == "key people":
            for noise in cell.select("style, sup"):
                noise.decompose()
            return re.sub(r"\s+", " ", cell.get_text(" ", strip=True))
    return None


def fetch_page_text(url: str) -> str | None:
    try:
        response = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=(7, 20))
        response.raise_for_status()
    except requests.RequestException:
        return None
    if "html" not in response.headers.get("Content-Type", ""):
        return None
    soup = BeautifulSoup(response.text, "html.parser")
    for noise in soup(["script", "style"]):
        noise.decompose()
    return soup.get_text(" ", strip=True)


def official_page_flags(
    companies: list[dict[str, Any]],
    pages: dict[str, str | None],
    seen: dict[str, str],
    today: date,
) -> tuple[list[dict[str, str]], dict[str, str]]:
    """Record when an issuer's own page last named the leader in role, and flag a disappearance."""
    flags, updated = [], {}
    for company in companies:
        for role in ROLES:
            record = company["roles"][role]
            key = f"{company['ticker']}:{role}"
            url = record.get("currentSourceUrl")
            if record.get("status") == "not-applicable" or not url:
                continue
            # A sighting only counts for the person currently recorded.
            last_seen = seen.get(key, "")
            if last_seen < record["roleStartDate"]:
                last_seen = ""
            text = pages.get(url)
            if text and named_with_role(record["name"], role, text):
                updated[key] = today.isoformat()
                continue
            if last_seen:
                updated[key] = last_seen
                if text:
                    flags.append({"kind": "left-official-page", "ticker": company["ticker"], "role": role,
                                  "detail": f"{record['name']} was listed in this role on {last_seen} but no longer is: {url}"})
    return flags, updated


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true", help="Run only the calendar and queue checks.")
    args = parser.parse_args()
    today = date.today()

    def load(name: str) -> Any:
        return json.loads((DATA / name).read_text(encoding="utf-8"))

    roster = {row["ticker"] for row in load("ftse100_constituents.json")}
    companies = [company for name in ("leadership_sources.json", "leadership_sources_expansion.json")
                 for company in load(name)["companies"] if company["ticker"] in roster]
    previous = json.loads(REPORT_PATH.read_text(encoding="utf-8")) if REPORT_PATH.exists() else {}
    seen = previous.get("lastSeenOnOfficialPage", {})
    key_people: dict[str, str] = {}
    pages: dict[str, str | None] = {}

    if not args.offline:
        session = requests.Session()
        session.headers["User-Agent"] = USER_AGENT
        session.mount("https://", HTTPAdapter(max_retries=Retry(
            total=4, backoff_factor=1, status_forcelist=(429, 500, 502, 503, 504), allowed_methods=("GET",))))
        titles = fetch_wikipedia_titles(session)

        def key_people_for(ticker: str) -> tuple[str, str | None]:
            try:
                return ticker, fetch_key_people(session, titles[ticker])
            except (requests.RequestException, KeyError, ValueError):
                return ticker, None

        urls = sorted({company["roles"][role]["currentSourceUrl"] for company in companies for role in ROLES
                       if company["roles"][role].get("currentSourceUrl")})
        with ThreadPoolExecutor(max_workers=3) as executor:
            key_people = {ticker: text for ticker, text in executor.map(key_people_for, sorted(roster)) if text}
        with ThreadPoolExecutor(max_workers=12) as executor:
            pages = dict(zip(urls, executor.map(fetch_page_text, urls)))
        if len(key_people) < len(roster) / 2:
            raise RuntimeError(f"Only {len(key_people)} Wikipedia records were readable; the cross-check is not working.")

    page_flags, seen = official_page_flags(companies, pages, seen, today) if pages else ([], seen)
    flags = [
        *calendar_flags(companies, load("succession_sources.json"), load("announcement_review_queue.json"), seen, today),
        *page_flags,
        *wikipedia_flags(companies, key_people, json.loads(REVIEWS_PATH.read_text(encoding="utf-8"))["reviews"]),
    ]
    flags.sort(key=lambda flag: (flag["kind"], flag["ticker"], flag["role"]))
    REPORT_PATH.write_text(json.dumps({
        "checkedAt": today.isoformat(),
        "policy": "A flag asks a person to recheck a fact against the issuer. No CEO or Chair record is changed automatically.",
        "wikipediaCompaniesRead": len(key_people),
        "officialPagesRead": sum(text is not None for text in pages.values()),
        "flags": flags,
        "lastSeenOnOfficialPage": dict(sorted(seen.items())),
    }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(flags)} leadership facts need a look; read {len(key_people)} Wikipedia records and "
          f"{sum(text is not None for text in pages.values())} of {len(pages)} official pages.")
    for flag in flags:
        print(f"- {flag['kind']} {flag['ticker']} {flag['role']}: {flag['detail'][:300]}")


if __name__ == "__main__":
    main()
